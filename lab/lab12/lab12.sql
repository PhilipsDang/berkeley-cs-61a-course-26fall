.read movies.sql
-- Lab 12: SQL
-- The line above creates the titles, principals, and names tables used in
-- every question (don't change it)


-- Q1: The 10 newest movies
CREATE TABLE newest AS
  SELECT title, year FROM titles ORDER BY year DESC, title LIMIT 10;


-- Q2: The number of movies over 3 hours long in each decade
CREATE TABLE long_decades AS
  SELECT ((year / 10) * 10) || "s" AS decade, COUNT(*) AS count FROM titles
  WHERE runtime > 180
  GROUP BY decade;


-- Q3: Movie characters with "dog" in their name
CREATE TABLE dog_movies AS
  SELECT title, character 
  FROM titles JOIN principals ON titles.tconst = principals.tconst
  WHERE character LIKE "%Dog%";


-- Q4: Actors who have been the lead in more than 10 movies
CREATE TABLE leads AS
  SELECT name, COUNT(*) AS lead_roles
  FROM principals JOIN names ON principals.nconst = names.nconst
  WHERE ordering = 1
  GROUP BY name HAVING COUNT(*) > 10;
