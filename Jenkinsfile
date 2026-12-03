pipeline {
    agent any

    environment {
        APP_IMAGE = "ruba-flask-app"
        APP_CONTAINER = "flask-live-container"
    }

    stages {
        stage('1. Test') {
            steps {
                echo 'Running automated tests...'
                sh 'docker run --rm -v "/home/ruba/ci-cd-flask-lab":/app -w /app python:3.11-slim python test_app.py'
            }
        }

        stage('2. Build') {
            steps {
                echo 'Building Docker image...'
                sh "docker build -t ${APP_IMAGE} ."
            }
        }

        stage('3. Deploy') {
            steps {
                echo 'Deploying container...'
                sh "docker rm -f ${APP_CONTAINER} || true"
                sh "docker run -d --name ${APP_CONTAINER} -p 5050:5000 ${APP_IMAGE}"
            }
        }
    }
}
