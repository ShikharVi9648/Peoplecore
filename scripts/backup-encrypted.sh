#!/usr/bin/env sh
set -eu
: "${BACKUP_AGE_RECIPIENT:?Set BACKUP_AGE_RECIPIENT to the age public recipient}"
: "${BACKUP_DIR:?Set BACKUP_DIR to a protected backup directory}"
mkdir -p "$BACKUP_DIR"
file="$BACKUP_DIR/peoplecore-$(date -u +%Y%m%dT%H%M%SZ).sql.age"
docker compose exec -T db sh -lc 'pg_dump -U "$POSTGRES_USER" -d "$POSTGRES_DB"' | age -r "$BACKUP_AGE_RECIPIENT" -o "$file"
printf 'Encrypted backup written: %s\n' "$file"
