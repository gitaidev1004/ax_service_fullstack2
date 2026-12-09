CREATE TABLE items (
    id          SERIAL       PRIMARY KEY,
    name        VARCHAR(100) NOT NULL,
    price       INTEGER      NOT NULL CHECK (price >= 0),
    is_active   BOOLEAN      NOT NULL DEFAULT TRUE
);
