from flask import flask,render_template
from flask import request,redirect,url_for
import os
app=flask(__name__)
@app.route('/')
def home():
    return render_template('registration.html')
@app.route('/registration',methods=['get','POST']
           def reigster():
               if request.method=='POST':
                   name=request.form['name']
                   email=request.form['email']
                   password=request.form['password']
                   return render_template('sucess.html')
if_name__=="__main__":
    port=int(os.enriron.get('PORT',5000))
    app.run(debug=true,host='0.0.0.0',port=port)S

