from flask import Flask, render_template,request
app = Flask(__name__)
JOBS = [
    {'title':'Python Developer','skills':'python,django,flask'},
    {'title':'Data Analyst','skills':'python,sql,excel'},
    {'title':'Web Designer','skills':'html,css,javascript'},
    {'title':'Accountant','skills':'excel,accounting,quickbooks'},

]
@app.route('/')
def home():
    return render_template('index.html')
@app.route('/search',methods=['POST'])
def search():
    user_skills = request.form.get('skills','').lower()
    user_skill_list = [s.strip() for s in user_skills.split(',')]

    results =[]
    for job in JOBS:
        job_skills = job['skills'].lower()
        match_count=0
        for skill in user_skill_list:
            if skill in job_skills:
                match_count +=1
            
        if match_count> 0:
            results.append({
                'title':job['title'],
                'match_count': match_count,
                'required_skills': job['skills']
            })
    
    return render_template('result.html', jobs=results, skills=user_skills)
if __name__ == '__main__':
    app.run(debug=True)