pipeline {
    agent any

    environment {
        DOCKER_HUB = "madhulapatishiva"
        BACKEND_IMAGE = "${DOCKER_HUB}/employee-backend:${BUILD_NUMBER}"
        FRONTEND_IMAGE = "${DOCKER_HUB}/employee-frontend:${BUILD_NUMBER}"
    }

    stages {

        stage('Checkout Source Code') {
            steps {
                checkout scm
            }
        }

        stage('Build Backend Docker Image') {
            steps {
                dir('backend') {
                    sh '''
                        docker build -t $BACKEND_IMAGE .
                    '''
                }
            }
        }

        stage('Build Frontend Docker Image') {
            steps {
                dir('frontend') {
                    sh '''
                        docker build -t $FRONTEND_IMAGE .
                    '''
                }
            }
        }

        stage('Verify Docker Images') {
            steps {
                sh '''
                    docker images
                '''
            }
        }

        stage('Login to Docker Hub') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_PASS'
                    )
                ]) {
                    sh '''
                        echo "$DOCKER_PASS" | docker login -u "$DOCKER_USER" --password-stdin
                    '''
                }
            }
        }

        stage('Push Backend Image') {
            steps {
                sh '''
                    docker push $BACKEND_IMAGE
                '''
            }
        }

        stage('Push Frontend Image') {
            steps {
                sh '''
                    docker push $FRONTEND_IMAGE
                '''
            }
        }

        stage('Stop Old Containers') {
            steps {
                sh '''
                    docker stop backend || true
                    docker rm backend || true

                    docker stop frontend || true
                    docker rm frontend || true
                '''
            }
        }

        stage('Deploy Backend') {
            steps {
                sh '''
                    docker run -d \
                    --name backend \
                    -p 5000:5000 \
                    $BACKEND_IMAGE]
                '''
            }
        }

        stage('Deploy Frontend') {
            steps {
                sh '''
                    docker run -d \
                    --name frontend \
                    -p 1111:80 \
                    $FRONTEND_IMAGE
                '''
            }
        }

        stage('Health Check') {
            steps {
                sh '''
                    sleep 10

                    curl -f http://localhost:5000

                    curl -f http://localhost:1111
                '''
            }
        }
    }

    post {

        success {
            echo 'Pipeline Completed Successfully.'
        }

        failure {
            echo 'Pipeline Failed.'
        }

        always {
            sh 'docker logout || true'
        }
    }
}
