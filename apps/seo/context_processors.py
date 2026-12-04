from .meta import build_meta


def site(request):
    """Fallback ``meta`` for pages whose view does not build one (e.g. 404)."""
    return {"default_meta": build_meta(title=None, path=request.path)}
