pipeline {
    agent {
        label 'warehouse-linux'
    }

    options {
        // Disable automatic default checkout so the explicit Checkout stage doesn't fetch twice
        skipDefaultCheckout(true)
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build') {
            steps {
              sh '''
                  rm -rf .venv
                  python3 -m venv .venv
                  .venv/bin/python3 -m pip install --upgrade pip
                  .venv/bin/python3 -m pip install -r requirements.txt
              '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    mkdir -p reports
                    .venv/bin/python3 -m pytest -v --junitxml=reports/junit.xml
                '''
            }
            post {
                always {
                    junit 'reports/junit.xml'
                }
            }
        }

        stage('Package') {
            steps {
                sh '.venv/bin/python3 -m zipfile -c "warehouse-app-${BUILD_NUMBER}.zip" app.py requirements.txt'
                archiveArtifacts artifacts: "warehouse-app-${BUILD_NUMBER}.zip", fingerprint: true
            }
        }
    }
}
