#!/usr/bin/env python3
"""Convenience launcher for the Russian Typing Trainer web app."""

import os
import uvicorn


def main() -> None:
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "8000"))
    print(f"Starting Клавиатура (Russian Typing Trainer) at http://{host}:{port}")
    uvicorn.run("backend.main:app", host=host, port=port, reload=False)


if __name__ == "__main__":
    main()
