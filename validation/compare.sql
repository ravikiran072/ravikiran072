-- Score both versions on the same counties. A negative delta favors the new model.
WITH paired AS (
  SELECT county_id,
         abs(original - target) AS old_error,
         abs(extended - target) AS new_error
  FROM predictions
)
SELECT count(*) AS counties,
       sum(new_error < old_error) AS improved,
       sum(new_error > old_error) AS worse,
       avg(old_error * old_error) AS old_mse,
       avg(new_error * new_error) AS new_mse,
       avg(old_error) AS old_mae,
       avg(new_error) AS new_mae,
       avg(new_error - old_error) AS delta_mae
FROM paired;
