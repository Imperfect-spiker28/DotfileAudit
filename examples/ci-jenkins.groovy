pipeline {
  agent any
  stages {
    stage('DotfileAudit') {
      steps { sh 'pip install -e . pytest && pytest -q' }
    }
  }
}
