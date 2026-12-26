pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Codigo descargado por Jenkins.'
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

    post {
        success {
            mail to: 'jesusgomezgsantiago@gmail.com',
                 subject: "Build OK: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                 body: "El pipeline se ejecuto correctamente.\n\nJob: ${env.JOB_NAME}\nBuild: ${env.BUILD_NUMBER}\nDetalles: ${env.BUILD_URL}"
        }
        failure {
            mail to: 'jesusgomezgsantiago@gmail.com',
                 subject: "Build FALLIDO: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                 body: "El pipeline ha fallado.\n\nJob: ${env.JOB_NAME}\nBuild: ${env.BUILD_NUMBER}\nDetalles: ${env.BUILD_URL}"
        }
    }
}
