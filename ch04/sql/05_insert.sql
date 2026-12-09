INSERT INTO members (email, name) VALUES
    ('hong@example.com', '홍길동'),
    ('kim@example.com',  '김영희'),
    ('park@example.com', '박철수');

INSERT INTO items (name, price) VALUES
    ('생수 2L', 1150),
    ('컵라면',  980),
    ('즉석밥',  1600);

INSERT INTO watchlists (member_id, item_id) VALUES
    (1, 1), (1, 2), (2, 1);
