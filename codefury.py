import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import os
from dotenv import load_dotenv # type: ignore
load_dotenv()
# SMTP Server settings

SMTP_SERVER = 'smtp.gmail.com'
SMTP_PORT = 465


USERNAME = os.getenv('GMAIL_USERNAME')
PASSWORD = os.getenv('GMAIL_PASSWORD') 
print(f"USERNAME={USERNAME}, PASSWORD={PASSWORD}")

#change subject
SUBJECT = "Invitation for University Students to Participate in IMPETUS 26.0 - Annual National-Level Technical Extravaganza by IEEE UVCE"


#change html content
html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>CodeFury 8.0 - Hackathon Invitation</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600&display=swap');

    body {
      background-color: #001f3f;
      color: #ffffff;
      font-family: 'Orbitron', Arial, Helvetica, sans-serif;
      margin: 0;
      padding: 0;
      text-align: center;
    }

    .container {
      max-width: 850px;
      margin: 0 auto;
      background-color: #002a5c;
      padding: 30px 25px;
      border-radius: 15px;
    }

    .header-image {
      width: 100%;
      height: auto;
      display: block;
      border-radius: 10px;
      margin-bottom: 20px;
    }

    .logo {
      font-size: clamp(2rem, 6vw, 4.5rem);
      font-family:Georgia,Arial,sans-serif;
      font-weight: bolder;
      color: #00cfff;
      margin-bottom: 8px;
      text-align: center;
    }

    .tagline {
      font-style: italic;
      color: #ffffff;
      margin-bottom: 18px;
      font-size: 15px;
      text-align: center;
    }

    h2 {
      color: #00cfff;
      font-size: 21px;
      border-bottom: 1px solid #00cfff;
      padding-bottom: 8px;
      margin-top: 30px;
    }

    p {
      font-size: 16px;
      color: #ffffff;
      line-height: 1.6;
      margin-bottom: 15px;
      text-align: justify;
    }

    .feature-box {
      background-color: #003366;
      padding: 12px 16px;
      margin-top: 18px;
      margin-bottom: 22px;
      border-left: 4px solid #00cfff;
      border-radius: 6px;
      font-size: 16px;
      color: #ffffff;
      text-align: justify;
    }

    .button-wrapper {
      text-align: center;
      margin: 30px 0 20px;
    }

    .button, .whatsapp-share-button {
      display: inline-block;
      padding: 12px 24px;
      font-size: 15px;
      font-weight: bold;
      border-radius: 30px;
      text-decoration: none;
      transition: all 0.3s ease;
      box-shadow: 0 0 10px #00cfff, 0 0 20px #0099ff;
    }

    .button {
      background-color: #00cfff;
      color: #001f3f;
    }

    .button:hover {
      background-color: #0099ff;
      color: #ffffff;
    }

    .whatsapp-share-button {
      background: linear-gradient(90deg, #25d366, #128C7E);
      color: white;
      box-shadow: 0 0 12px #25d366, 0 0 20px #128C7E;
    }

    .whatsapp-share-button:hover {
      background: #1ebc5d;
      color: #ffffff;
    }

.footer {
  color: #88aacc;
  font-size: 15px;
  margin-top: 30px;
  border-top: 1px solid #00cfff;
  padding-top: 12px;
  text-align: center;
}

.footer a {
  color: #a8d8ff;
  text-decoration: none;
  margin: 0 5px;
  display: inline-block;
}

.footer a:hover {
  color: #00cfff;
  text-decoration: underline;
}
  </style>
</head>
<body>
  <div class="container">
    <img src="https://i.postimg.cc/2SpNQ4Ds/imggg.jpg" alt="CodeFury 8.0 Banner" class="header-image" />
<div class="title">
    <h1 class="logo">CodeFury 8.0</h1>
    <p class="tagline"><strong>Annual National-Level Hackathon</strong></p>
    <p class="tagline">Fury in Code, Ready to Explode 💥</p>
</div>
    <h2>About IEEE UVCE & Computer Society</h2>
    <p><strong>IEEE UVCE</strong> is the student branch of IEEE at University of Visvesvaraya College of Engineering under the IEEE Bangalore Section. Since 2001, it has empowered students through innovation, research, and leadership via national and global IEEE initiatives.</p>
    <p><strong>IEEE UVCE Computer Society</strong> drives tech-centric activities such as coding contests, hackathons, and skill-building workshops—enabling members to become industry-ready professionals.</p>

    <div class="feature-box">
      ✨ With 25+ Years of Excellence and 500+ Members, IEEE UVCE strives with the motto "Striding Ahead".
    </div>

    <h2>About CodeFury 8.0</h2>
    <p><strong>CodeFury</strong> is our flagship Annual National-Level hackathon hosted by IEEE UVCE Computer Society. This 24-hour online coding marathon invites students from across India to develop solutions to real-world problems under high-pressure timelines.</p>
    <p>Participants will receive three themes, each with a unique problem statement. Teams must select one and develop a solution using a tech stack of their choice—be it a web or mobile app.</p>
    <p>Focus is on <strong>innovation, technical depth, and execution quality</strong>. Build impactful, scalable solutions that make a difference!</p>

    <div class="feature-box">
      👥 Team Size: 1–4 Members<br/>
      💰 Registration Fee: ₹120 per head<br/>
      🌐 Mode: 100% Online<br/>
      🧠 500+ Participants<br/>
      🕒 24 Hours of Hacking<br/>
      🏆 ₹60K+ Prize Pool
    </div>

    <div class="button-wrapper">
      <a href="https://codefury.sbs/" class="button">🚀 Register Now</a>
    </div>

    <div class="button-wrapper">
      <a class="whatsapp-share-button" target="_blank" href="https://wa.me/?text=*Greetings%20from%20IEEE%20UVCE!*%0A%0A_%22Great%20things%20never%20come%20from%20comfort%20zones.%22_%0A%0A*CodeFury%208.0*%20is%20the%20flagship%20Annual%20National-Level%20online%20hackathon%20hosted%20by%20*IEEE%20UVCE%20Computer%20Society*.%20This%2024-hour%20coding%20marathon%20brings%20together%20student%20innovators%20from%20across%20India%20to%20tackle%20real-world%20challenges%20using%20a%20tech%20stack%20of%20their%20choice%20(web%20or%20app).%0A%0A%F0%9F%91%A5%20*Team%20Size:*%201%E2%80%934%20members%0A%F0%9F%92%B0%20*Registration:*%20%E2%82%B9120%20per%20participant%0A%0A%F0%9F%8F%86%20*Prizes%20Worth%20%E2%82%B960%2C000%2B*%0A%F0%9F%A5%87%20*1st%20Prize:*%20%E2%82%B920%2C000%0A%F0%9F%A5%88%20*2nd%20Prize:*%20%E2%82%B915%2C000%0A%F0%9F%A5%89%20*3rd%20Prize:*%20%E2%82%B910%2C000%0A%F0%9F%8E%96%EF%B8%8F%20*Consolation%20Prizes%20worth%20%E2%82%B915%2C000%20%2B%20Special%20Mentions*%0A%0A%F0%9F%8C%90%20*Website:*%20https%3A%2F%2Fcodefury.sbs%2F%0A%F0%9F%93%8C%20*Register%20Now:*%20https%3A%2F%2Funstop.com%2Fo%2FeyWD58I%3Flb%3DqyWQPa8">
        📲 Share on WhatsApp
      </a>
    </div>

    <div class="footer">
      <p>Warm Regards,<br><strong>Team IEEE UVCE - Computer Society</strong></p>
      <p>
        <a href="https://www.instagram.com/ieee.uvce.cs/" target="_blank">Instagram</a> |
        <a href="https://www.facebook.com/share/16xsPUSmT3/" target="_blank">Facebook</a>
      </p>
    </div>
  </div>
</body>
</html>

"""






#recipient_emails = ["ieee@uvce.ac.in","yashaswinirao12@gmail.com","mohithmonnappa.ta@gmail.com","nikhilhegde303@gmail.com","prajwalsgowda18@gmail.com","bharathpnambiar@ieee.org","mohithmonnappa.ta@ieee.org","vaishnavinm15@ieee.org","sanjayvgk@ieee.org","hegdepunithramesh@ieee.org","jyothikav@ieee.org","shashikantkalal@ieee.org"]

recipient_emails = ["principal@jssateb.ac.in", "principalubdt@gmail.com", "hvbyregowda@gmail.com", "principal@kssem.edu.in", "principal@sjce.ac.in",
"principal@cmrit.ac.in", "principalmrit15@gmail.com", "dir.soa.hms@gmail.com", "principal@sahyadri.edu.in", "principal@atria.edu",
"principal@rvce.edu.in", "bnmitprincipal@gmail.com", "principal@bnmit.in", "principalrymec@gmail.com", "principal@rymec.in",
"principal@ewit.edu.in", "principal@navkisce.ac.in", "veeresh1971@gmail.com", "principalamruta@gmail.com", "director@cittumkur.org",
"sureshtumkur@yahoo.com", "principal@vemanait.edu.in", "principal@git.edu", "keerthiresearch@yahoo.com", "narayana.bv73@gmail.com",
"principalmmct@cmc.ac.in", "thippeswamy@vtu.ac.in", "shreedharkolekar@gmail.com", "guru14swamy@gmail.com", "aswathmu@gmail.com",
"dbit.principal@gmail.com", "ppl-dsce@dayanandasagar.edu", "vsramamurthy@yahoo.com", "director@nittesoa.ac.in", "director_nittesoa@nitte.edu.in",
"principal@rrce.org", "ytk_gowda@yahoo.com", "principal@newhorizonindia.edu", "principal@veerappanistyecs.org", "gecramatal@gmail.com",
"principal@pes.edu", "santhoshkumarg@ewce.edu.in", "principal@vvce.ac.in", "suriakls@gmail.com", "principal@sjbit.edu.in",
"principal@mitkundapura.com", "becprincipal@yahoo.com", "principaldrsmce@gmail.com", "principal@kittiptur.ac.in", "gttcpgmys@gmail.com",
"anita.dpal@gmail.com", "principal@sode-edu.in", "pplgeckrpet2018@gmail.com", "principal.kitm@gmail.com", "principal.rvca@rvei.edu.in",
"ndg0021@gmail.com", "shanthalageck@gmail.com", "principalkct@rediffmail.com", "zakirsab@gmail.com", "principal@klecet.edu.in",
"principal.nit@navodaya.edu.in", "director@isab.in", "meenakshirpatil@gmail.com", "MSATHYA15@gmail.com", "sheerazzaidi@hotmail.com",
"kgchandrashekar@yahoo.com", "principalait@acharya.ac.in", "principal@pdit.ac.in", "principal.apsce@gmail.com", "r.nagaraja@yahoo.com",
"principal@drttit.edu.in", "principal.ksit@gmail.com", "ajenggcollege@gmail.com", "sskul@pes.edu", "principal@hsit.ac.in",
"principal@bce.org.in", "director.asa2016@gmail.com", "principal@beads.edu.in", "ravishankarmcn@gmail.com", "principal@yit.edu.in",
"principal@bitm.edu.in", "principal@ncetmail.com", "principal@saividya.ac.in", "principalbarch@gsss.edu.in", "principal@rljit.in",
"principal@sgbit.edu.in", "principal@bgscet.ac.in", "mmbenal@gmail.com", "principal@gmit.ac.in", "kalpana_manchali123@yahoo.com",
"prashanthbanakar77@gmail.com", "praveena.gowda@gmail.com", "dsk.bce@gmail.com", "mahe_awati@yahoo.com", "principal@nie.ac.in",
"gcemprincipal@gmail.com", "gsapprincipal@gopalancolleges.com", "gcemprincipal@gopalancolleges.com", "nsriram3999@gmail.com",
"principal@mcehassan.ac.in", "principal@pdaengg.com", "principal.rvitm@rvei.edu.in", "mvlatte@rediffmail.com", "principal@sit.ac.in",
"principal@wcfa.ac.in", "principalaiet08@gmail.com", "engprincipal@theoxford.edu", "principal@mitmysore.in", "principal@sdmit.in",
"principal@btibangalore.org", "drsaleembti@gmail.com", "bmssa.office@gmail.com", "principalsvgi@gmail.com", "coorgcitprincipal@gmail.com",
"principal@dsatm.edu.in", "principal@gsss.edu.in", "aaad.archi@gmail.com", "sreeramareddy90@gmail.com", "ctjayadeva@yahoo.com",
"gtraju1990@yahoo.com", "principal@sjec.ac.in", "principal@mmec.edu.in", "principal.gecch@gmail.com", "bshivakumara@gmail.com",
"rkcivil2008@gmail.com", "narayanbyrappa53@gmail.com", "principal.ait.t@gmail.com", "anami_basu@hotmail.com", "mushtaqbhavikatti@yahoo.com",
"basavaraj971@gmail.com", "principal@sapthagiri.edu.in", "principal@bitmangalore.edu.in", "suresha_rec@rediffmail.com",
"director.bmsarch@gmail.com", "principal@hkbk.edu.in", "dean@sjbsap.edu.in", "sasi_mun@rediffmail.com", "mahendrakv@gmail.com",
"hpjagga@gmail.com", "principal@jnnce.ac.in", "channu2k3@yahoo.com", "ramismk@pace.edu.in", "principal@rgit.ac.in",
"gundannavarganesh1@gmail.com", "principal@sjcit.ac.in", "principal@rvca.in", "acs.exam@gmail.com", "msvgi@yahoo.com",
"deanbgssap.edu.in", "2014bgssap@gmail.com", "principal@kssa.edu.in", "principalengg@mvjce.edu.in", "principal@msa.edu.in",
"pplgect@gmail.com", "shravankerur@yahoo.com", "principal@jainbgm.in", "principal@drait.edu.in", "vasthu.arch@gmail.com",
"sditprincipal@gmail.com", "tjitprincipal@tjohngroup.com", "gpkbms@gmail.com", "principal@shrideviengineering.org",
"principal@sjmit.ac.in", "principaljvit@gmail.com", "principal@sirmvit.edu", "nvrnaidu@gmail.com","principal@rnsit.ac.in","pro@gcu.edu.in","info@jyothyit.ac.in", "principal@sit.ac.in","info@sirmvit.edu", "admn@msrit.edu","principal@msrit.edu", "principal@dsatm.edu.in", "facility-head@dsatm.edu.in","hodaiml@dsatm.edu.in","hod-csd@dsatm.edu.in","deanacademics@dsatm.edu.in", "hod.eee@dsatm.edu.in", "hodise@dsatm.edu.in","provc@reva.edu.in","info@reva.edu.in","hod-me@dayanandasagar.edu","hod-rai@dayanandasagar.edu","hod-ise@dayanandasagar.edu","hod-eee@dayanandasagar.edu","hod-csd@dayanandasagar.edu","hod-csds@dayanandasagar.edu","hod-cse@dayanandasagar.edu"
]



# Setup SMTP connection
with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT) as server:
    server.login(USERNAME, PASSWORD)
    
    for i,email in enumerate(recipient_emails):
        try:
            message = MIMEMultipart()
            message["From"] = USERNAME
            message["To"] = email
            message["Subject"] = SUBJECT
            
            message.attach(MIMEText(html_content, "html"))
            
            server.sendmail(USERNAME, email, message.as_string())
            print(f"{i}. Email sent to {email}")
        except Exception as e:
            print(f"Failed to send email to {email}: {e}")
print("All emails sent successfully!")

#run the python file using command line or terminal:
#python codefury.py