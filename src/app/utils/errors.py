# File: src/app/utils/errors.py
from typing import Any, Dict, Optional
from fastapi import Request
from fastapi.responses import JSONResponse


def problem_response(
    status: int,
    title: str,
    detail: str,
    request: Optional[Request] = None,
    type_: str = "about:blank",
    extra: Optional[Dict[str, Any]] = None,
) -> JSONResponse:
    instance = request.url.path if request else ""
    body: Dict[str, Any] = {
        "type": type_,
        "title": title,
        "status": status,
        "detail": detail,
        "instance": instance,
    }
    if extra:
        body.update(extra)
    return JSONResponse(status_code=status, content=body)
