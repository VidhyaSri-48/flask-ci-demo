
pipeline {
    agent any

    options {
        timeout(time: 15, unit: 'MINUTES')
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '10'))
        skipDefaultCheckout()
    }

    environment {
        APP_NAME = 'flask-devops-app'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Environment') {
            steps {
                sh '''
                    python3 --version
                    python3 -m venv .venv-jenkins

                    .venv-jenkins/bin/python -m pip install \
                        -r requirements.txt

                    .venv-jenkins/bin/python -m pip install pytest
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    .venv-jenkins/bin/python -m pytest \
                        -v --junitxml=report.xml
                '''
            }
        }

        stage('Package') {
            steps {
                sh '''
                    mkdir -p dist

                    tar -czf dist/flask-app.tar.gz \
                        app.py requirements.txt
                '''

                archiveArtifacts artifacts: 'dist/*.tar.gz',
                                 fingerprint: true
            }
        }
    }

    post {
        always {
            junit testResults: 'report.xml',
                  allowEmptyResults: true
        }

        success {
            echo 'Application tested and packaged successfully'
        }

        failure {
            echo 'Pipeline failed. Check console output.'
        }
    }
}
