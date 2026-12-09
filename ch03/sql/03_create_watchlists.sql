CREATE TABLE watchlists (
    id          SERIAL    PRIMARY KEY,
    member_id   INTEGER   NOT NULL REFERENCES members(id) ON DELETE CASCADE,
    item_id     INTEGER   NOT NULL REFERENCES items(id)   ON DELETE CASCADE,
    created_at  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (member_id, item_id)
);
