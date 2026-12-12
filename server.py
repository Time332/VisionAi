#!/usr/bin/env python3
"""Zero-dependency local host & Gemini API proxy for Vision Studio."""

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

MODEL_FALLBACKS = [
    "gemini-3.5-flash-lite",
    "gemini-3.8-flash",
    "gemini-4-hydrogen",
    "gemini-4-neon",
]

ANALYSIS_SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "definition": {"type": "STRING"},
        "summary": {"type": "STRING"},
        "tags": {"type": "ARRAY", "items": {"type": "STRING"}},
    },
    "required": ["definition", "summary", "tags"],
}


def call_gemini(api_key: str, primary_model: str, parts: list, structured: bool = False):
    candidates = [primary_model] + [m for m in MODEL_FALLBACKS if m != primary_model]
    last_error = "Gemini API request failed"

    for model_id in candidates:
        encoded_model = urllib.parse.quote(model_id, safe="")
        encoded_key = urllib.parse.quote(api_key, safe="")
        url = (
            f"https://generativelanguage.googleapis.com/v1beta/models/"
            f"{encoded_model}:generateContent?key={encoded_key}"
        )

        payload = {"contents": [{"role": "user", "parts": parts}]}
        if structured:
            payload["generationConfig"] = {
                "responseMimeType": "application/json",
                "responseSchema": ANALYSIS_SCHEMA,
            }

        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        try:
            with urllib.request.urlopen(req, timeout=45) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            text = (
                data.get("candidates", [{}])[0]
                .get("content", {})
                .get("parts", [{}])[0]
                .get("text", "")
            )
            if not text:
                raise RuntimeError("Empty response from Gemini API")
            return text, model_id
        except urllib.error.HTTPError as err:
            raw = err.read().decode("utf-8", errors="replace")
            try:
                msg = json.loads(raw).get("error", {}).get("message", f"HTTP {err.code}")
            except Exception:
                msg = f"HTTP {err.code}: {raw[:200]}"
            last_error = msg
            if err.code == 404 or "not found" in msg.lower() or "no longer available" in msg.lower():
                continue
            raise RuntimeError(msg)

    raise RuntimeError(last_error)


class VisionStudioHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/", ""):
            self.path = "/VisionStudio.html"
        elif self.path == "/api/health":
            self._send_json(200, {"status": "ok", "runtime": "python"})
            return
        super().do_GET()

    def do_POST(self):
        if self.path != "/api/chat":
            self._send_json(404, {"error": "Endpoint not found"})
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            body = json.loads(self.rfile.read(length).decode("utf-8"))
        except Exception:
            self._send_json(400, {"error": "Invalid JSON request body"})
            return

        api_key = (body.get("api_key") or os.environ.get("GEMINI_API_KEY") or "").strip()
        if not api_key:
            self._send_json(
                401,
                {"error": "No Gemini API key provided. Set GEMINI_API_KEY or add a key in Settings."},
            )
            return

        kind = body.get("kind", "text_only")
        model = (body.get("model") or MODEL_FALLBACKS[0]).strip()

        try:
            if kind == "analyze_image":
                instruction = body.get("prompt") or (
                    "Analyze this image. Provide a concise definition of the primary subject, "
                    "a 2-3 sentence visual summary covering lighting, colors, and composition, "
                    "and 6-8 descriptive lowercase tags."
                )
                parts = [
                    {"text": instruction},
                    {
                        "inlineData": {
                            "mimeType": body.get("mime_type", "image/png"),
                            "data": body.get("image_base64", ""),
                        }
                    },
                ]
                raw_text, model_used = call_gemini(api_key, model, parts, structured=True)
                self._send_json(
                    200,
                    {
                        "type": "analysis",
                        "analysis": json.loads(raw_text),
                        "model_used": model_used,
                    },
                )

            elif kind == "follow_up":
                question = body.get("question", "")
                parts = [
                    {
                        "text": f"Answer this follow-up question concisely about the previously analyzed image: {question}"
                    },
                    {
                        "inlineData": {
                            "mimeType": body.get("mime_type", "image/png"),
                            "data": body.get("image_base64", ""),
                        }
                    },
                ]
                text, model_used = call_gemini(api_key, model, parts, structured=False)
                self._send_json(200, {"type": "message", "text": text, "model_used": model_used})

            else:
                prompt = body.get("prompt", "")
                parts = [
                    {
                        "text": (
                            "You are Vision AI inside an image definer, summarizer, and tagger studio. "
                            f"Reply concisely and conversationally to: {prompt}"
                        )
                    }
                ]
                text, model_used = call_gemini(api_key, model, parts, structured=False)
                self._send_json(200, {"type": "message", "text": text, "model_used": model_used})

        except Exception as exc:
            self._send_json(502, {"error": str(exc)})

    def _send_json(self, status: int, payload: dict):
        encoded = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)

    def log_message(self, fmt, *args):
        print(f"[Vision Studio] {self.address_string()} - {fmt % args}")


if __name__ == "__main__":
    directory = os.path.dirname(os.path.abspath(__file__))
    os.chdir(directory)
    port = int(sys.argv[1]) if len(sys.argv) > 1 else int(os.environ.get("PORT", "8000"))
    server = ThreadingHTTPServer(("127.0.0.1", port), VisionStudioHandler)
    print(f"Vision Studio running at http://localhost:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server.")
        server.server_close()