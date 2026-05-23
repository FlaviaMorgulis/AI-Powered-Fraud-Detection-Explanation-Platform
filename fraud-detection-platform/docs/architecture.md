Architecture (ASCII)

[User Browser] -> [Flask Web App (API + UI)] -> [Postgres / SQLite]
                                |
                                -> [ML Model (joblib) stored in /ml/models]

Deployment notes:
- Use ECS/Fargate or EC2 behind ALB
- Store artifacts in S3, push logs to CloudWatch
- Use RDS for Postgres in production
