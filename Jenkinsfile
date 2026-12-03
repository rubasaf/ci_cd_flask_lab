pipeline {
    agent any

    environment {
        APP_IMAGE = "ruba-flask-app"
        APP_CONTAINER = "flask-live-container"
    }

    stages {
        stage('1. Build') {
            steps {
                echo 'Building Docker image...'
                sh "docker build -t ${APP_IMAGE} ."
            }
        }

        stage('2. Test') {
            steps {
                echo 'Running automated tests inside built image...'
                sh "docker run --rm ${APP_IMAGE} python test_app.py"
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
