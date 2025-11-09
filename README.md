

docker exec -it da-spark-master \
  spark-submit \
    --master spark://spark-master:7077 \
    --deploy-mode client \
    /opt/spark/apps/my_job.py
