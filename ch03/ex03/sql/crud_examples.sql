-- INSERT
INSERT INTO posts (title, content) VALUES ('Hello', '첫 글입니다');

-- SELECT
SELECT id, title, content, created_at FROM posts WHERE id = 1;

-- UPDATE
UPDATE posts SET title = 'Updated', updated_at = now() WHERE id = 1;

-- DELETE
DELETE FROM posts WHERE id = 1;