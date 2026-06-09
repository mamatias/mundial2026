CREATE TABLE users (
    id              UUID PRIMARY KEY,
    username        VARCHAR(100) NOT NULL UNIQUE,
    pwd             VARCHAR(100) NOT NULL,
    display_name    VARCHAR(200),
    created_at      TIMESTAMP NOT NULL DEFAULT NOW()
);