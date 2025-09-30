from biometric import app
import subprocess

# Get the hostname of the local machine

subprocess.Popen(['start', 'python', 'qr_code.py'], shell=True)
if __name__ == "__main__":
    
    app.run(host= "0.0.0.0",debug= True, port= 8000)
