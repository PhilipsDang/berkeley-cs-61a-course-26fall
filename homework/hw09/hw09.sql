-- Homework 9: SQL

-- Dogs, their parents, and size classifications (don't change these tables)
CREATE TABLE parents (parent TEXT, child TEXT);

INSERT INTO parents VALUES
  ("ace", "bella"),
  ("ace", "charlie"),
  ("daisy", "hank"),
  ("finn", "ace"),
  ("finn", "daisy"),
  ("finn", "ginger"),
  ("ellie", "finn");

CREATE TABLE dogs (name TEXT, fur TEXT, height INTEGER);

INSERT INTO dogs VALUES
  ("ace",     "long",  26),
  ("bella",   "short", 52),
  ("charlie", "long",  47),
  ("daisy",   "long",  46),
  ("ellie",   "short", 35),
  ("finn",    "curly", 32),
  ("ginger",  "short", 28),
  ("hank",    "curly", 31);

CREATE TABLE sizes (size TEXT, min INTEGER, max INTEGER);

INSERT INTO sizes VALUES
  ("toy",      24, 28),
  ("mini",     28, 35),
  ("medium",   35, 45),
  ("standard", 45, 60);


-- Q1: All dogs with parents ordered by decreasing height of their parent
CREATE TABLE by_parent_height AS
  SELECT child
  FROM parents JOIN dogs ON parents.parent = dogs.name
  ORDER BY height DESC;


-- Q2: The size of each dog
CREATE TABLE size_of_dogs AS
  SELECT name, size FROM dogs
  JOIN sizes ON dogs.height > sizes.min AND dogs.height <= sizes.max;


-- Q3: [Optional] Filling out this helper table is recommended
CREATE TABLE siblings AS
  SELECT a.child AS sibling1, b.child AS sibling2
  FROM parents AS a JOIN parents AS b ON a.parent = b.parent
  WHERE sibling1 < sibling2;

-- Q3: Sentences about siblings that are the same size
CREATE TABLE sentences AS
  SELECT "The two siblings, " || sibling1 || " and " || sibling2 || ", have the same size: " || a.size
  FROM siblings JOIN size_of_dogs AS a JOIN size_of_dogs as b ON a.name = sibling1 AND b.name = sibling2
  WHERE a.size = b.size;


-- Q4: Height range for each fur type where all of the heights differ by no more than 30% from the average height
CREATE TABLE low_variance AS
  SELECT fur, (MAX(height) - MIN(height)) AS height_range
  FROM dogs
  GROUP BY fur HAVING MIN(height) >= (AVG(height) * 0.7) AND MAX(height) <= (AVG(height) * 1.3);
