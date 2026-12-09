-- 열 추가
ALTER TABLE items ADD COLUMN category VARCHAR(50);

-- 열 이름 변경
ALTER TABLE items RENAME COLUMN category TO category_name;

-- 자료형 변경
ALTER TABLE items ALTER COLUMN category_name TYPE VARCHAR(100);

-- 기본값 지정
ALTER TABLE items ALTER COLUMN category_name SET DEFAULT '기타';

-- 열 삭제
ALTER TABLE items DROP COLUMN category_name;
