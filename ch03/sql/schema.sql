-- 마켓브리프 데이터 스키마 v1.0

CREATE TABLE members (
    id          SERIAL       PRIMARY KEY,
    email       VARCHAR(255) NOT NULL UNIQUE,
    name        VARCHAR(50)  NOT NULL,
    is_active   BOOLEAN      NOT NULL DEFAULT TRUE,
    created_at  TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE items (
    id          SERIAL       PRIMARY KEY,
    name        VARCHAR(100) NOT NULL,
    price       INTEGER      NOT NULL CHECK (price >= 0),
    is_active   BOOLEAN      NOT NULL DEFAULT TRUE
);

CREATE TABLE watchlists (
    id          SERIAL    PRIMARY KEY,
    member_id   INTEGER   NOT NULL REFERENCES members(id) ON DELETE CASCADE,
    item_id     INTEGER   NOT NULL REFERENCES items(id)   ON DELETE CASCADE,
    created_at  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (member_id, item_id)
);

CREATE TABLE summaries (
    id          SERIAL    PRIMARY KEY,
    item_id     INTEGER   NOT NULL REFERENCES items(id) ON DELETE CASCADE,
    content     TEXT      NOT NULL,
    created_at  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE sources (
    id          SERIAL       PRIMARY KEY,
    summary_id  INTEGER      NOT NULL REFERENCES summaries(id) ON DELETE CASCADE,
    title       VARCHAR(200) NOT NULL,
    url         VARCHAR(500),
    collected_at TIMESTAMP   NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 자주 쓰는 조회에 색인을 둔다
CREATE INDEX idx_watchlists_member ON watchlists (member_id);
CREATE INDEX idx_summaries_item    ON summaries (item_id, created_at DESC);
CREATE INDEX idx_sources_summary   ON sources (summary_id);
