"""One account per e-mail address, case-insensitive (docs/DATABASE.md, Phase 8).

django.contrib.auth's User has no such constraint and is not ours to change, so the
index is created with SQL. Works on PostgreSQL and SQLite; empty e-mails (e.g. a
superuser made without one) are left out.
"""

from django.db import migrations

INDEX = "accounts_user_email_ci_uniq"


class Migration(migrations.Migration):
    dependencies = [
        ("accounts", "0001_initial"),
        ("auth", "0012_alter_user_first_name_max_length"),
    ]

    operations = [
        migrations.RunSQL(
            sql=f"CREATE UNIQUE INDEX {INDEX} ON auth_user (LOWER(email)) WHERE email <> ''",
            reverse_sql=f"DROP INDEX {INDEX}",
        ),
    ]
