pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'python3 -m venv venv'
                sh 'venv/bin/pip install -r requirements.txt'
            }
        }

        stage('Code Style (PEP8)') {
            steps {
                sh 'venv/bin/flake8 . --exclude=venv'
            }
        }

        stage('Run UI Tests') {
            environment {
                HEADLESS = '1'
                CHROME_BIN = '/usr/bin/chromium'
                CHROMEDRIVER_PATH = '/usr/bin/chromedriver'
            }
            steps {
                script {
                    catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
                        sh 'venv/bin/pytest'
                    }
                }
            }
        }
    }

    post {
        always {
            allure includeProperties: false, jdk: '', commandline: 'allure', results: [[path: 'reports/allure-results']]
        }
    }
}
