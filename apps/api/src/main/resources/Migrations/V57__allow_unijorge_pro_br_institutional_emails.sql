DO $$
DECLARE
    old_domain_constraint text;
BEGIN
    SELECT c.conname
      INTO old_domain_constraint
      FROM pg_constraint c
      JOIN pg_class t ON t.oid = c.conrelid
      JOIN pg_namespace n ON n.oid = t.relnamespace
     WHERE n.nspname = 'nite_connect'
       AND t.relname = 'members'
       AND c.contype = 'c'
       AND pg_get_constraintdef(c.oid) LIKE '%institutional_email%'
       AND pg_get_constraintdef(c.oid) LIKE '%unijorge%';

    IF old_domain_constraint IS NULL THEN
        RAISE EXCEPTION 'Expected institutional email domain constraint was not found';
    END IF;

    EXECUTE format('ALTER TABLE nite_connect.members DROP CONSTRAINT %I', old_domain_constraint);
END $$;

ALTER TABLE nite_connect.members
    ADD CONSTRAINT members_institutional_email_domain_check
    CHECK (institutional_email ~ '^[^@[:space:]]+@unijorge\.(com|pro)\.br$');
