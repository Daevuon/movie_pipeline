--   Total row count
SELECT COUNT(show_id) AS total_rows FROM public.netflix_movies;

--   movies should not be NULL
SELECT COUNT(show_id) AS null_movies FROM public.netflix_movies WHERE title IS NULL;

--   Release year should be populated
SELECT COUNT(show_id) AS null_release_years FROM public.netflix_movies WHERE release_year IS NULL;

--   Ratings distribution (see how many rows per rating)
SELECT rating, COUNT(show_id) AS cnt 
FROM public.netflix_movies 
GROUP BY rating 
ORDER BY cnt DESC;

--   Check duplicates (same title + release year)
SELECT title, release_year, COUNT(show_id) 
FROM public.netflix_movies 
GROUP BY title, release_year 
HAVING COUNT(show_id) > 1 
LIMIT 20;