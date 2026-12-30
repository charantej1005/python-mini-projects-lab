import io, sqlite3, zipfile
from pathlib import Path
from datetime import date
import streamlit as st

st.set_page_config(page_title="Charan Teja | Python Portfolio", page_icon="🐍", layout="wide")
DB = Path(__file__).with_name("mini_projects.db")

def db():
    c = sqlite3.connect(DB, check_same_thread=False)
    c.row_factory = sqlite3.Row
    return c

with db() as c:
    c.execute("""CREATE TABLE IF NOT EXISTS students(
        roll_no INTEGER PRIMARY KEY, name TEXT NOT NULL, department TEXT NOT NULL,
        marks REAL NOT NULL CHECK(marks BETWEEN 0 AND 100))""")
    c.execute("""CREATE TABLE IF NOT EXISTS expenses(
        id INTEGER PRIMARY KEY AUTOINCREMENT, spent_on TEXT NOT NULL, category TEXT NOT NULL,
        amount REAL NOT NULL CHECK(amount > 0), description TEXT)""")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
.stApp{background:#f5f7fb;color:#19243a}
[data-testid="stSidebar"]{background:#14213a}
[data-testid="stSidebar"] *{color:#f2f5ff!important}
.hero{background:linear-gradient(120deg,#152744,#344b82 62%,#7565b2);padding:34px;border-radius:22px;color:white;margin-bottom:22px}
.hero h1{font-family:Manrope,sans-serif;color:white;font-size:2.3rem;line-height:1.2}
.hero p{color:#e1e8ff;font-size:1.03rem;max-width:760px}
.kicker{font-size:.72rem;letter-spacing:.14em;font-weight:800;color:#aebfff}
.card{background:white;border:1px solid #e5eaf3;border-radius:16px;padding:20px;min-height:170px;box-shadow:0 5px 18px #26385a0b}
.card h3{font-family:Manrope,sans-serif;color:#1b2942;margin:7px 0}
.card p{color:#66738a;font-size:.92rem}
.tag{display:inline-block;background:#edf0ff;color:#40539a;border-radius:30px;padding:5px 10px;margin:3px;font-size:.75rem;font-weight:700}
h1,h2,h3{font-family:Manrope,sans-serif}
div[data-testid="stMetric"]{background:white;border:1px solid #e5eaf3;border-radius:13px;padding:13px}
.stButton>button,.stDownloadButton>button{border-radius:10px;font-weight:700}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🐍 Charan Teja")
    st.caption("PYTHON DEVELOPER PORTFOLIO")
    st.divider()
    page = st.radio("NAVIGATION", ["🏠 Overview","🧩 Projects","🎓 Student Manager","💸 Expense Tracker","🧠 Python Quiz","📁 File Organizer","👨‍💻 About"], label_visibility="collapsed")
    st.divider()
    st.caption("Python · SQL · Software Development")
    st.markdown("[GitHub](https://github.com/) · [LinkedIn](https://www.linkedin.com/)")
    st.caption("Update these links with your own profiles.")

def title(k, h, sub):
    st.markdown(f'<div class="kicker">{k}</div><h2>{h}</h2><p style="color:#69768c;margin-top:-8px">{sub}</p>', unsafe_allow_html=True)

def card(icon, name, desc, tags):
    t = "".join(f'<span class="tag">{x}</span>' for x in tags)
    st.markdown(f'<div class="card"><div style="font-size:1.7rem">{icon}</div><h3>{name}</h3><p>{desc}</p>{t}</div>', unsafe_allow_html=True)

if page == "🏠 Overview":
    st.markdown("""<div class="hero"><div class="kicker">WELCOME TO MY DIGITAL WORKSPACE</div>
    <h1>Hi, I'm Charan Teja.<br> I build practical things with Python.</h1>
    <p>Assistant Professor in Computer Science and Engineering, interested in software development,
    programming education and building useful applications.</p>
    <span class="tag">Python</span><span class="tag">SQLite</span><span class="tag">Streamlit</span><span class="tag">Problem Solving</span></div>""", unsafe_allow_html=True)
    title("PORTFOLIO SNAPSHOT","A little about this lab","Four hands-on applications brought together in one place.")
    a,b,c,d=st.columns(4)
    a.metric("Mini projects","04"); b.metric("Language","Python"); c.metric("Database","SQLite"); d.metric("Hosting","Streamlit")
    title("BUILD · PRACTISE · EXPLORE","Featured projects","Select a project from the left navigation to try it.")
    x,y=st.columns(2)
    with x: card("🎓","Student Management System","Create, search, update and delete student records.",["Python","SQLite","CRUD"])
    with y: card("💸","Personal Expense Tracker","Record expenses, view category totals and export transactions.",["Python","SQLite","CSV"])
    x,y=st.columns(2)
    with x: card("🧠","Python Quiz Application","Test Python and SQL knowledge with instant scoring.",["Python","Quiz Logic"])
    with y: card("📁","Automatic File Organizer","Group uploaded files by type and download an organized ZIP.",["Pathlib","ZIP"])
    st.info("Learning/demo application. Avoid entering sensitive personal or financial information.")

elif page == "🧩 Projects":
    title("PROJECT GALLERY","Small projects. Practical learning.","Four applications demonstrating programming logic, databases and file handling.")
    x,y=st.columns(2)
    with x: card("🎓","Student Management System","Database-backed student record CRUD and search.",["SQLite","Forms","Search"])
    with y: card("💸","Personal Expense Tracker","Expense log with category summaries and CSV export.",["SQLite","Aggregation","CSV"])
    x,y=st.columns(2)
    with x: card("🧠","Python Quiz Application","Multiple-choice quiz with score and explanations.",["Lists","Conditions"])
    with y: card("📁","Automatic File Organizer","Categorizes uploaded files and packages them into a ZIP.",["Pathlib","ZIP"])

elif page == "🎓 Student Manager":
    title("PROJECT 01","Student Management System","Create, read, update and delete student records.")
    with st.form("add_student",clear_on_submit=True):
        st.subheader("Add a student")
        a,b=st.columns(2); roll=a.number_input("Roll number",1,step=1); name=b.text_input("Student name")
        dept=a.selectbox("Department",["CSE","IT","ECE","EEE","Mechanical","Civil","Other"])
        marks=b.number_input("Marks",0.0,100.0,step=0.5)
        add=st.form_submit_button("＋ Add student",type="primary")
    if add:
        if not name.strip(): st.error("Enter a student name.")
        else:
            try:
                with db() as c: c.execute("INSERT INTO students VALUES(?,?,?,?)",(int(roll),name.strip(),dept,float(marks)))
                st.success("Student added."); st.rerun()
            except sqlite3.IntegrityError: st.error("Roll number already exists.")
    with db() as c: rows=c.execute("SELECT * FROM students ORDER BY roll_no").fetchall()
    a,b=st.columns(2); a.metric("Students registered",len(rows)); b.metric("Average marks",f"{sum(r['marks'] for r in rows)/len(rows):.1f}" if rows else "—")
    if rows:
        st.subheader("Update or delete")
        chosen=st.selectbox("Select roll number",[r["roll_no"] for r in rows]); r=next(x for x in rows if x["roll_no"]==chosen)
        depts=["CSE","IT","ECE","EEE","Mechanical","Civil","Other"]
        with st.form("edit_student"):
            n=st.text_input("Name",r["name"]); dep=st.selectbox("Department",depts,index=depts.index(r["department"]) if r["department"] in depts else 6)
            m=st.number_input("Marks",0.0,100.0,float(r["marks"]),step=0.5); save=st.form_submit_button("Save changes")
        if save:
            if not n.strip(): st.error("Name cannot be empty.")
            else:
                with db() as c: c.execute("UPDATE students SET name=?,department=?,marks=? WHERE roll_no=?",(n.strip(),dep,m,chosen))
                st.success("Updated."); st.rerun()
        if st.button("Delete selected student"):
            with db() as c: c.execute("DELETE FROM students WHERE roll_no=?",(chosen,))
            st.success("Deleted."); st.rerun()
    st.subheader("Student records")
    q=st.text_input("Search by name, roll number or department")
    with db() as c:
        found=c.execute("SELECT * FROM students WHERE CAST(roll_no AS TEXT) LIKE ? OR LOWER(name) LIKE ? OR LOWER(department) LIKE ?",(f"%{q.lower()}%",)*3).fetchall()
    st.dataframe([dict(r) for r in found],use_container_width=True,hide_index=True)

elif page == "💸 Expense Tracker":
    title("PROJECT 02","Personal Expense Tracker","Record spending, review categories and export your transactions.")
    with st.form("expense",clear_on_submit=True):
        a,b=st.columns(2); day=a.date_input("Expense date",date.today()); cat=b.selectbox("Category",["Food","Travel","Education","Shopping","Bills","Health","Other"])
        amount=a.number_input("Amount (₹)",min_value=0.0,step=10.0); desc=b.text_input("Description (optional)")
        save=st.form_submit_button("＋ Save expense",type="primary")
    if save:
        if amount<=0: st.error("Amount must be greater than zero.")
        else:
            with db() as c: c.execute("INSERT INTO expenses(spent_on,category,amount,description) VALUES(?,?,?,?)",(day.isoformat(),cat,float(amount),desc.strip()))
            st.success("Expense saved."); st.rerun()
    with db() as c:
        exp=c.execute("SELECT * FROM expenses ORDER BY spent_on DESC,id DESC").fetchall()
        total=c.execute("SELECT COALESCE(SUM(amount),0) total FROM expenses").fetchone()["total"]
        summary=c.execute("SELECT category,SUM(amount) total FROM expenses GROUP BY category ORDER BY total DESC").fetchall()
    a,b=st.columns(2); a.metric("Total expenses",f"₹{total:,.2f}"); b.metric("Transactions",len(exp))
    st.subheader("Category summary")
    if summary:
        st.bar_chart({r["category"]:r["total"] for r in summary}); st.dataframe([dict(r) for r in summary],hide_index=True,use_container_width=True)
    else: st.caption("Add an expense to see a summary.")
    st.subheader("Transactions")
    if exp:
        st.dataframe([dict(r) for r in exp],hide_index=True,use_container_width=True)
        did=st.selectbox("Transaction ID to delete",[r["id"] for r in exp])
        if st.button("Delete transaction"):
            with db() as c: c.execute("DELETE FROM expenses WHERE id=?",(did,))
            st.success("Deleted."); st.rerun()
        csv="date,category,amount,description\n"+"\n".join(f'"{r["spent_on"]}","{r["category"]}",{r["amount"]},"{(r["description"] or "").replace(chr(34),chr(34)*2)}"' for r in exp)
        st.download_button("⬇ Download CSV",csv,"expenses.csv","text/csv")

elif page == "🧠 Python Quiz":
    title("PROJECT 03","Python Knowledge Check","Answer all five questions and review explanations after submission.")
    qs=[
      ("Which keyword defines a function?",["func","def","function","define"],"def","Python uses def to define a function."),
      ("Which type stores True or False?",["int","str","bool","list"],"bool","bool represents True and False."),
      ("Which list method adds an item at the end?",["add()","push()","append()","insert_end()"],"append()","append(value) adds an item at the end of a list."),
      ("Which SQL command retrieves records?",["GET","SELECT","FETCH","OPEN"],"SELECT","SELECT retrieves rows from a database table."),
      ("Which module provides Python SQLite access?",["sqlite3","database","sql","dbconnect"],"sqlite3","sqlite3 is part of Python's standard library.")]
    with st.form("quiz"):
        answers=[]
        for i,(question,opts,correct,why) in enumerate(qs): answers.append(st.radio(f"Q{i+1}. {question}",opts,index=None,key=f"q{i}"))
        submit=st.form_submit_button("Submit answers",type="primary")
    if submit:
        if any(x is None for x in answers): st.warning("Please answer every question.")
        else:
            score=sum(a==q[2] for a,q in zip(answers,qs)); st.success(f"Your score: {score}/{len(qs)}"); st.progress(score/len(qs))
            for i,(a,q) in enumerate(zip(answers,qs)):
                with st.expander(f"{'✅' if a==q[2] else '❌'} Question {i+1}"):
                    st.write("Correct answer:",q[2]); st.write(q[3])

elif page == "📁 File Organizer":
    title("PROJECT 04","Automatic File Organizer","Preview file categories and download an organized ZIP.")
    st.warning("For browser safety, this organizes only files you upload. It cannot scan or modify your computer automatically.")
    groups={"Images":{".jpg",".jpeg",".png",".gif",".webp",".svg"},"Documents":{".pdf",".doc",".docx",".txt",".ppt",".pptx",".xls",".xlsx",".csv"},"Videos":{".mp4",".mkv",".avi",".mov",".webm"},"Audio":{".mp3",".wav",".aac",".ogg",".m4a"},"Archives":{".zip",".rar",".7z",".tar",".gz"}}
    files=st.file_uploader("Choose files",accept_multiple_files=True)
    if files:
        plan=[]
        for f in files:
            ext=Path(f.name).suffix.lower(); cat=next((k for k,v in groups.items() if ext in v),"Others"); plan.append((f,cat))
        st.dataframe([{"File":f.name,"Category":cat,"Size KB":round(f.size/1024,1)} for f,cat in plan],hide_index=True,use_container_width=True)
        buff=io.BytesIO()
        with zipfile.ZipFile(buff,"w",zipfile.ZIP_DEFLATED) as z:
            for f,cat in plan: z.writestr(f"{cat}/{Path(f.name).name}",f.getvalue())
        st.download_button("⬇ Download organized ZIP",buff.getvalue(),"organized_files.zip","application/zip",type="primary")
    else: st.caption("Upload sample files to preview the organizer.")

elif page == "👨‍💻 About":
    title("ABOUT","Daram Charan Teja","Teaching, learning and building with technology.")
    st.markdown("""<div class="card"><h3>Assistant Professor · Computer Science and Engineering</h3>
    <p>I enjoy explaining technical concepts, solving programming problems and building practical software projects.
    This portfolio demonstrates programming logic, database operations, data handling and interactive application development.</p></div>""",unsafe_allow_html=True)
    a,b=st.columns(2)
    with a:
        st.subheader("Education")
        st.markdown("**M.Tech — Computer Science and Engineering**  \nVasavi College of Engineering · 2024–2026  \nCGPA: 9.25\n\n**B.Tech — Computer Science and Engineering**  \nVardhaman College of Engineering · 2020–2024  \nCGPA: 6.59")
    with b:
        st.subheader("Technical interests")
        st.markdown("• Python programming\n• SQL and database concepts\n• Web application development\n• Software development\n• Artificial Intelligence and Machine Learning")
    st.info("Update the GitHub and LinkedIn links in the sidebar with your actual profile URLs.")

st.markdown("<p style='text-align:center;color:#8a94a8;font-size:.8rem;padding:24px'>Built with Python · Streamlit · SQLite | Learning by building</p>",unsafe_allow_html=True)
