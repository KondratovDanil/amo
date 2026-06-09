pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Create Dataset') {
            agent {
                dockerfile {
                    filename 'Dockerfile.create'
                    dir '.'
                }
            }
            steps {
                sh 'python create_dataset.py'
                stash includes: 'data/data_train.csv', name: 'dataset'
            }
        }

        stage('Train Model') {
            agent {
                dockerfile {
                    filename 'Dockerfile.train'
                    dir '.'
                }
            }
            steps {
                unstash 'dataset'
                sh 'python train_model.py'
                stash includes: 'data/model.pkl', name: 'model'
            }
        }

        stage('Make Prediction') {
            agent {
                dockerfile {
                    filename 'Dockerfile.predict'
                    dir '.'
                }
            }
            steps {
                unstash 'model'
                sh 'python make_prediction.py'
            }
        }
    }
}