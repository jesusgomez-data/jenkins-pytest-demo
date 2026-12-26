pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Código descargado por Jenkins.'
            }
        }
        stage('Instalar dependencias') {
            steps {
                sh 'pip3 install --break-system-packages -r requirements.txt'
            }
        }
        stage('Correr tests') {
            steps {
                sh 'python3 -m pytest'
            }
        }
    }
}
