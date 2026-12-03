CREATE TABLE finals (hall TEXT, course TEXT);

INSERT INTO finals VALUES
  ("RSF", "61A"),
  ("Wheeler", "61A"),
  ("Pimentel", "61A"),
  ("Li Ka Shing", "61A"),
  ("Stanley", "61A"),
  ("RSF", "61B"),
  ("Wheeler", "61B"),
  ("Morgan", "61B"),
  ("Wheeler", "61C"),
  ("Pimentel", "61C"),
  ("Soda 310", "61C"),
  ("Soda 306", "10"),
  ("RSF", "70");

CREATE TABLE sizes (room TEXT, seats INTEGER);

INSERT INTO sizes VALUES
  ("RSF", 900),
  ("Wheeler", 700),
  ("Pimentel", 500),
  ("Li Ka Shing", 300),
  ("Stanley", 300),
  ("Morgan", 100),
  ("Soda 306", 80),
  ("Soda 310", 40),
  ("Soda 320", 30);

CREATE TABLE sharing AS
  SELECT a.hall AS hall, a.course AS first, b.course AS second
  FROM finals AS a JOIN finals AS b ON a.hall = b.hall
  WHERE first < second;

CREATE TABLE pairs AS
  SELECT a.room || " and " || b.room || " together have " || (a.seats + b.seats) || " seats" AS rooms
  FROM sizes AS a JOIN sizes AS b ON a.room < b.room
  WHERE (a.seats + b.seats) >= 1000
  ORDER BY (a.seats + b.seats) DESC;

CREATE TABLE seats AS
  SELECT course, SUM(seats) AS total
  FROM finals JOIN sizes ON finals.hall = sizes.room
  GROUP BY finals.course
  HAVING COUNT(*) >= 2;

CREATE TABLE shared AS
  SELECT a.course, COUNT(DISTINCT a.hall) AS shared
  FROM finals AS a JOIN finals AS b ON a.hall = b.hall
  WHERE a.course != b.course
  GROUP BY a.course;