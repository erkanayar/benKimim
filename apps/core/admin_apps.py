from django.contrib.admin.apps import AdminConfig as DjangoAdminConfig


class AdminConfig(DjangoAdminConfig):
    """``django.contrib.admin`` with the 2FA admin site as ``admin.site``.

    Kept out of ``apps.core.apps`` so that module still has a single AppConfig.
    """

    default_site = "apps.core.admin_site.BenkimimAdminSite"
