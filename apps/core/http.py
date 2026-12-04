from django.views.decorators.cache import cache_control

# Public, cookie-free pages: short CDN cache on Vercel, then serve stale while refreshing
# (docs/ARCHITECTURE.md §6). Browsers revalidate (no max-age).
public_cache = cache_control(public=True, s_maxage=60, stale_while_revalidate=300)
