pipeline {
    agent any
    stages {
        stage('Build') {
            steps {
                sh 'echo building'
                sh 'cp env.example .env'
                sh '''#!/bin/bash 
                    virtualenv venv
                    cd venv/bin
                    source activate
                    cd ../..
                    pip install -r requirements.txt
                    '''
            }
        }
        stage('Test') {
            steps {
                sh 'echo testing'
                sh '''#!/bin/bash 
                    virtualenv venv
                    cd venv/bin
                    source activate
                    cd ../..
                    python manage.py test
                    '''
            }
        }
        stage('Deploy to Staging') {
            steps {
                sh 'echo deploying'
                sh 'ssh deploy@192.168.17.128 -o StrictHostKeyChecking=no "bash /var/www/devsearch/scripts/deploy.sh"'
            }
        }
        stage('Deploy to Production') {
            input{
                message "Shall we deploy to production?"
                ok "Yes please"
            }
            steps {
                sh 'echo deploying'
                sh 'ssh teja@192.168.17.130 -o StrictHostKeyChecking=no "bash /var/www/devsearch/scripts/deploy.sh"'
            }
        }
    }
    // Apply to whole pipeline
    post { 
        failure {
            mail bcc: '',body:"<b>Failed jenkins build</b><br>Project: ${env.JOB_NAME} \
            <br>Build Number: ${env.BUILD_NUMBER} <br> URL of the build: ${env.BUILD_URL}", cc:'', \
            charset: 'UTF-8', from: 'jenkins@jenkins.test', mimeType: 'text/html', replyTo:'put@tst',  subject: "Error CI: Project Name -> ${env.JOB_NAME}", 
            to: "notifications@jenkins.test";
        }
    }
}