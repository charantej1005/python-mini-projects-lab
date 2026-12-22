import sqlite3, io, zipfile
from pathlib import Path
from datetime import date
import streamlit as st

st.set_page_config(page_title='Python Mini Projects Lab', page_icon='🐍', layout='wide')
DB = Path(__file__).with_name('mini_projects.db')

def connect():
    c=sqlite3.connect(DB, check_same_thread=False); c.row_factory=sqlite3.Row; return c

def init_db():
    with connect() as c:
        c.execute('CREATE TABLE IF NOT EXISTS students (roll_no INTEGER PRIMARY KEY, name TEXT NOT NULL, department TEXT NOT NULL, marks REAL NOT NULL CHECK(marks BETWEEN 0 AND 100))')
        c.execute('CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY AUTOINCREMENT, spent_on TEXT NOT NULL, category TEXT NOT NULL, amount REAL NOT NULL CHECK(amount > 0), description TEXT)')
init_db()

st.title('🐍 Python Mini Projects Lab')
st.caption('Four beginner-friendly Python projects in one interactive portfolio.')
st.info('Learning/demo application. Free-hosted local SQLite data may reset on restarts or redeployments. Do not enter sensitive personal or financial information.')
t1,t2,t3,t4=st.tabs(['🎓 Student Management','💸 Expense Tracker','🧠 Quiz Application','📁 File Organizer'])

with t1:
    st.header('Student Management System')
    st.write('Manage student records with Create, Read, Update and Delete (CRUD) operations.')
    with st.form('add_student',clear_on_submit=True):
        a,b=st.columns(2)
        roll=a.number_input('Roll number',min_value=1,step=1)
        name=b.text_input('Student name')
        dept=a.selectbox('Department',['CSE','IT','ECE','EEE','Mechanical','Civil','Other'])
        marks=b.number_input('Marks',min_value=0.0,max_value=100.0,step=0.5)
        add=st.form_submit_button('Add student',type='primary')
    if add:
        if not name.strip(): st.error('Enter a student name.')
        else:
            try:
                with connect() as c: c.execute('INSERT INTO students VALUES (?,?,?,?)',(int(roll),name.strip(),dept,float(marks)))
                st.success('Student added.'); st.rerun()
            except sqlite3.IntegrityError: st.error('Roll number already exists.')
    with connect() as c: rows=c.execute('SELECT * FROM students ORDER BY roll_no').fetchall()
    if rows:
        st.subheader('Update or delete')
        ids=[r['roll_no'] for r in rows]; chosen=st.selectbox('Choose roll number',ids)
        r=next(x for x in rows if x['roll_no']==chosen)
        with st.form('edit_student'):
            n=st.text_input('Name',r['name']); d=st.selectbox('Department',['CSE','IT','ECE','EEE','Mechanical','Civil','Other'],index=['CSE','IT','ECE','EEE','Mechanical','Civil','Other'].index(r['department']) if r['department'] in ['CSE','IT','ECE','EEE','Mechanical','Civil','Other'] else 6); m=st.number_input('Marks',0.0,100.0,float(r['marks']),step=0.5)
            save=st.form_submit_button('Save changes')
        if save:
            if not n.strip(): st.error('Name cannot be empty.')
            else:
                with connect() as c: c.execute('UPDATE students SET name=?,department=?,marks=? WHERE roll_no=?',(n.strip(),d,m,chosen))
                st.success('Updated.'); st.rerun()
        if st.button('Delete selected student'):
            with connect() as c: c.execute('DELETE FROM students WHERE roll_no=?',(chosen,))
            st.success('Deleted.'); st.rerun()
    st.subheader('Student records')
    q=st.text_input('Search by name, roll number or department')
    with connect() as c: found=c.execute('SELECT * FROM students WHERE CAST(roll_no AS TEXT) LIKE ? OR LOWER(name) LIKE ? OR LOWER(department) LIKE ? ORDER BY roll_no',(f'%{q.lower()}%',f'%{q.lower()}%',f'%{q.lower()}%')).fetchall()
    st.dataframe([dict(x) for x in found],use_container_width=True,hide_index=True)

with t2:
    st.header('Personal Expense Tracker')
    with st.form('expense',clear_on_submit=True):
        a,b=st.columns(2); day=a.date_input('Expense date',date.today()); cat=b.selectbox('Category',['Food','Travel','Education','Shopping','Bills','Health','Other']); amount=a.number_input('Amount (₹)',min_value=0.0,step=10.0); desc=b.text_input('Description (optional)'); save=a.form_submit_button('Add expense',type='primary')
    if save:
        if amount<=0: st.error('Amount must be greater than zero.')
        else:
            with connect() as c: c.execute('INSERT INTO expenses(spent_on,category,amount,description) VALUES(?,?,?,?)',(day.isoformat(),cat,float(amount),desc.strip()))
            st.success('Expense saved.'); st.rerun()
    with connect() as c:
        exp=c.execute('SELECT * FROM expenses ORDER BY spent_on DESC,id DESC').fetchall(); total=c.execute('SELECT COALESCE(SUM(amount),0) total FROM expenses').fetchone()['total']; summary=c.execute('SELECT category,SUM(amount) total FROM expenses GROUP BY category ORDER BY total DESC').fetchall()
    x,y=st.columns(2); x.metric('Total expenses',f'₹{total:,.2f}'); y.metric('Transactions',len(exp))
    st.subheader('Category summary')
    if summary: st.bar_chart({r['category']:r['total'] for r in summary}); st.dataframe([dict(r) for r in summary],hide_index=True,use_container_width=True)
    else: st.caption('Add an expense to see a summary.')
    st.subheader('Transactions')
    if exp:
        st.dataframe([dict(r) for r in exp],hide_index=True,use_container_width=True)
        delete_id=st.selectbox('Transaction ID to delete',[r['id'] for r in exp])
        if st.button('Delete transaction'):
            with connect() as c: c.execute('DELETE FROM expenses WHERE id=?',(delete_id,))
            st.success('Deleted.'); st.rerun()
        csv='date,category,amount,description\n'+'\n'.join(f'{r["spent_on"]},{r["category"]},{r["amount"]},"{(r["description"] or "").replace(chr(34),chr(34)*2)}"' for r in exp)
        st.download_button('Download CSV',csv,'expenses.csv','text/csv')

with t3:
    st.header('Python Quiz Application')
    qs=[('Which keyword defines a function?',['func','def','function','define'],'def','Python uses def to define a function.'),('Which type stores True or False?',['int','str','bool','list'],'bool','bool represents True and False.'),('Which list method adds an item at the end?',['add()','push()','append()','insert_end()'],'append()','append(value) adds an item at the end of a list.'),('Which SQL command retrieves records?',['GET','SELECT','FETCH','OPEN'],'SELECT','SELECT retrieves rows from a database table.'),('Which module provides Python SQLite access?',['sqlite3','database','sql','dbconnect'],'sqlite3','sqlite3 is included in the Python standard library.')]
    with st.form('quiz'):
        answers=[]
        for i,(question,opts,correct,why) in enumerate(qs): answers.append(st.radio(f'Q{i+1}. {question}',opts,index=None,key=f'q{i}'))
        submit=st.form_submit_button('Submit quiz',type='primary')
    if submit:
        if any(a is None for a in answers): st.warning('Please answer every question.')
        else:
            score=sum(a==q[2] for a,q in zip(answers,qs)); st.success(f'Your score: {score}/{len(qs)}')
            for i,(a,q) in enumerate(zip(answers,qs)):
                st.markdown(('✅' if a==q[2] else '❌')+f' **Q{i+1}: {"Correct" if a==q[2] else "Correct answer: "+q[2]}** — {q[3]}')

with t4:
    st.header('Automatic File Organizer')
    st.warning('For browser safety, this organizes only files you upload here. It cannot silently scan or change files on your computer.')
    files=st.file_uploader('Choose files',accept_multiple_files=True)
    groups={'Images':{'.jpg','.jpeg','.png','.gif','.webp','.svg'},'Documents':{'.pdf','.doc','.docx','.txt','.ppt','.pptx','.xls','.xlsx','.csv'},'Videos':{'.mp4','.mkv','.avi','.mov','.webm'},'Audio':{'.mp3','.wav','.aac','.ogg','.m4a'},'Archives':{'.zip','.rar','.7z','.tar','.gz'}}
    if files:
        plan=[]
        for f in files:
            ext=Path(f.name).suffix.lower(); category=next((k for k,v in groups.items() if ext in v),'Others'); plan.append((f,category))
        st.dataframe([{'File':f.name,'Category':c,'Size KB':round(f.size/1024,1)} for f,c in plan],hide_index=True,use_container_width=True)
        if st.button('Prepare organized ZIP',type='primary'):
            buff=io.BytesIO()
            with zipfile.ZipFile(buff,'w',zipfile.ZIP_DEFLATED) as z:
                for f,c in plan: z.writestr(f'{c}/{Path(f.name).name}',f.getvalue())
            st.download_button('Download organized_files.zip',buff.getvalue(),'organized_files.zip','application/zip')
    else: st.caption('Upload sample files to preview the organizer.')

st.divider(); st.caption('Built with Python, Streamlit and SQLite for learning and portfolio demonstration.')
