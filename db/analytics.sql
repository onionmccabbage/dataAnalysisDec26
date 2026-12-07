
CREATE TABLE users(id INTEGER PRIMARY KEY, country TEXT, signed_up TEXT);
CREATE TABLE events(id INTEGER PRIMARY KEY, user_id INTEGER REFERENCES users(id), event_name TEXT NOT NULL, occurred_at TEXT NOT NULL, properties TEXT NOT NULL);
INSERT INTO users VALUES(1,'India','2026-01-01'),(2,'UK','2026-01-01'),(3,'India','2026-01-02'),(4,'USA','2026-01-03'),(5,'UK','2026-01-03'),(6,'Canada','2026-01-04'),(7,'USA','2026-01-04'),(8,'India','2026-01-05');
WITH RECURSIVE n(x) AS (VALUES(1) UNION ALL SELECT x+1 FROM n WHERE x<600)
INSERT INTO events SELECT x, 1+(x%7), CASE WHEN x%10=0 THEN 'purchase' WHEN x%3=0 THEN 'signup' ELSE 'page_view' END, datetime('2026-01-06', '+'||(x%20)||' days', '+'||(x%24)||' hours'), json_object('device',CASE WHEN x%2=0 THEN 'mobile' ELSE 'desktop' END,'value',CASE WHEN x%10=0 THEN 20+(x%5)*10 ELSE 0 END) FROM n;