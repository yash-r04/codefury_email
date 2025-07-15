import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import os
from dotenv import load_dotenv # type: ignore

# SMTP Server settings
SMTP_SERVER = "smtpout.secureserver.net"
SMTP_PORT = 465
load_dotenv()

USERNAME = os.getenv('USERNAME')
PASSWORD = os.getenv('PASSWORD') 


SUBJECT = "Invitation for University Students to Participate in Aventus 3.0 Hackathon"


html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Aventus 3.0 Hackathon Invitation & Sponsorship</title>
  <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" rel="stylesheet">
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;700&family=Roboto:wght@300;400;500&display=swap');
    
    body {
      background-color: #000000;
      color: #d0f0c0;
      font-family: 'Roboto', 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
      margin: 0;
      padding: 0;
      line-height: 1.6;
    }
    
    .container {
      max-width: 800px;
      margin: 20px auto;
      background: linear-gradient(135deg, #0a0a0a 0%, #121212 100%);
      padding: 40px;
      border-radius: 15px;
      box-shadow: 0 0 30px rgba(0, 255, 0, 0.3);
    }
    
    .header {
      text-align: center;
      border-bottom: 1px solid rgba(0, 255, 0, 0.3);
      padding-bottom: 25px;
      margin-bottom: 30px;
    }
    
    .logo {
      font-family: 'Orbitron', sans-serif;
      font-size: 2.5rem;
      margin: 0;
      background: linear-gradient(90deg, #00ff00, #00cc66);
      -webkit-background-clip: text;
      background-clip: text;
      -webkit-text-fill-color: transparent;
      letter-spacing: 2px;
    }
    
    .logo-img {
      max-height: 60px;
      vertical-align: middle;
      margin-right: 10px;
    }
    
    .tagline {
      font-style: italic;
      color: #a0a0a0;
      margin-top: 5px;
      font-size: 1.1rem;
    }
    
    .tagline strong {
      color: #00ff00;
    }
    
    h1, h2, h3 {
      font-family: 'Orbitron', sans-serif;
      color: #00ff00;
      margin-top: 30px;
      margin-bottom: 15px;
    }
    
    h2 {
      border-bottom: 1px solid rgba(0, 255, 0, 0.2);
      padding-bottom: 8px;
      font-size: 1.4rem;
    }
    
    p {
      font-size: 16px;
      color: #c0c0c0;
      line-height: 1.8;
      margin-bottom: 15px;
    }
    
    .highlight {
      color: #00ff00;
      font-weight: 500;
    }
    
    .button {
      display: inline-block;
      margin: 25px 10px 10px;
      padding: 14px 28px;
      background: linear-gradient(90deg, #00ff00, #00cc66);
      color: black;
      font-weight: bold;
      border-radius: 50px;
      text-decoration: none;
      font-size: 16px;
      font-family: 'Orbitron', sans-serif;
      letter-spacing: 1px;
      transition: all 0.3s;
      border: none;
      box-shadow: 0 4px 15px rgba(0, 255, 0, 0.4);
    }
    
    .button:hover {
      background: linear-gradient(90deg, #00cc66, #00ff00);
      transform: translateY(-2px);
      box-shadow: 0 6px 20px rgba(0, 255, 0, 0.5);
    }
    
    .track-list, .prize-list, .benefit-list, .sponsor-list {
      list-style: none;
      padding-left: 10px;
      margin: 20px 0;
    }
    
    .track-list li, .prize-list li, .benefit-list li, .sponsor-list li {
      padding: 10px 15px;
      margin-bottom: 8px;
      background: rgba(0, 255, 0, 0.05);
      border-left: 3px solid #00ff00;
      border-radius: 3px;
      color: #c0c0c0;
    }
    
    .track-list li:hover, .prize-list li:hover, .benefit-list li:hover, .sponsor-list li:hover {
      background: rgba(0, 255, 0, 0.1);
    }
    
    .track-icon, .prize-icon, .benefit-icon, .sponsor-icon {
      color: #00ff00;
      margin-right: 10px;
      width: 20px;
      display: inline-block;
      text-align: center;
    }
    
    .event-details {
      background: rgba(0, 255, 0, 0.05);
      border-radius: 10px;
      padding: 20px;
      margin: 25px 0;
      border: 1px solid rgba(0, 255, 0, 0.2);
    }
    
    .event-details p {
      margin: 10px 0;
    }
    
    .social-links {
      margin-top: 30px;
      display: flex;
      justify-content: center;
      gap: 15px;
    }
    

    
    .social-links a:hover {
      background: rgba(0, 255, 0, 0.2);
      transform: translateY(-3px);
    }
    
    .whatsapp-share {
      background: linear-gradient(90deg, #25d366, #128C7E) !important;
      color: white !important;
    }
    
    .whatsapp-button {
      display: inline-block;
      margin: 25px 10px 10px;
      padding: 14px 28px;
      background: linear-gradient(90deg, #25d366, #128C7E);
      color: white;
      font-weight: bold;
      border-radius: 50px;
      text-decoration: none;
      font-size: 16px;
      font-family: 'Orbitron', sans-serif;
      letter-spacing: 1px;
      transition: all 0.3s;
      border: none;
      box-shadow: 0 4px 15px rgba(37, 211, 102, 0.4);
    }
    
    .whatsapp-button:hover {
      transform: translateY(-2px);
      box-shadow: 0 6px 20px rgba(37, 211, 102, 0.5);
    }
    
    .section {
      margin: 40px 0;
    }
    
    .footer {
      text-align: center;
      margin-top: 40px;
      padding-top: 20px;
      border-top: 1px solid rgba(0, 255, 0, 0.3);
      color: #888;
    }
    
    .footer strong {
      color: #00ff00;
    }
    
    .cta-section {
      text-align: center;
      margin: 40px 0;
    }
    
    .special-award {
      background: linear-gradient(90deg, rgba(0, 255, 0, 0.05), rgba(0, 255, 0, 0.1));
      border-radius: 10px;
      padding: 15px;
      margin-top: 20px;
    }
    
    .special-award h3 {
      color: #00ff00;
      margin-top: 0;
      font-size: 1.2rem;
    }
    
    .special-award ul {
      margin-bottom: 0;
    }
    
    @media (max-width: 768px) {
      .container {
        padding: 20px;
        margin: 10px;
      }
      
      .button, .whatsapp-button {
        display: block;
        margin: 15px auto;
        width: 80%;
      }
    }

    .invitation-box {
      background: linear-gradient(135deg, rgba(0, 255, 0, 0.05) 0%, rgba(0, 255, 0, 0.1) 100%);
      border-radius: 15px;
      padding: 30px;
      margin: 40px auto;
      position: relative;
      max-width: 600px;
      overflow: hidden;
      border: 1px solid rgba(0, 255, 0, 0.2);
    }

    .pulse-border {
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      bottom: 0;
      border: 2px solid rgba(0, 255, 0, 0.3);
      border-radius: 15px;
      animation: pulse 2s infinite;
    }

    @keyframes pulse {
      0% { transform: scale(1); opacity: 1; }
      50% { transform: scale(1.02); opacity: 0.5; }
      100% { transform: scale(1); opacity: 1; }
    }

    .invitation-icon {
      font-size: 2.5rem;
      color: #00ff00;
      margin-bottom: 20px;
      display: block;
      text-align: center;
    }

    .invitation-title {
      font-family: 'Orbitron', sans-serif;
      color: #00ff00;
      text-align: center;
      font-size: 1.8rem;
      margin-bottom: 20px;
      text-transform: uppercase;
      letter-spacing: 2px;
    }

    .invitation-text {
      text-align: center;
      color: #d0f0c0;
      font-size: 1.1rem;
      margin-bottom: 25px;
    }

    .invitation-features {
      list-style: none;
      padding: 0;
      margin: 0 0 30px 0;
    }

    .invitation-features li {
      color: #c0c0c0;
      margin: 12px 0;
      padding-left: 30px;
      position: relative;
      font-size: 1.1rem;
      transition: transform 0.3s ease;
    }

    .invitation-features li:hover {
      transform: translateX(10px);
      color: #d0f0c0;
    }

    .invitation-features li i {
      position: absolute;
      left: 0;
      color: #00ff00;
      font-size: 1rem;
    }

    .invitation-cta {
      text-align: center;
    }

    .invitation-button {
      background: linear-gradient(90deg, #00ff00, #00cc66);
      padding: 15px 40px;
      font-size: 1.1rem;
      text-transform: uppercase;
      letter-spacing: 2px;
    }

    .invitation-button:hover {
      transform: translateY(-3px);
      box-shadow: 0 8px 25px rgba(0, 255, 0, 0.4);
    }

    @media (max-width: 768px) {
      .invitation-box {
        margin: 20px 10px;
        padding: 20px;
      }
      
      .invitation-title {
        font-size: 1.5rem;
      }
      
      .invitation-features li {
        font-size: 1rem;
      }
    }
  </style>
</head>
<body>
  <div class="container">
    <div class="header">
      <h1 class="logo"><img src="https://i.ibb.co/pr6V6mt5/logo.png" alt="Aventus Logo" class="logo-img"> AVENTUS 3.0</h1>
    <p class="tagline">Where AI Thrives and Technology Flourishes. <strong>#WTF</strong></p>
    </div>
    <div style="text-align: center;">
      <a href="https://ibb.co/6003Sfyy"><img src="https://i.ibb.co/jkkcY188/863.webp" alt="863" border="0"></a>
    </div>
    <div class="section">
    <h2>About Aventus 3.0</h2>
    <p><strong class="highlight">Aventus 3.0</strong> is the premier national-level 24-hour innovation marathon, hosted by the DSCE Innovation Council and Department of AI & ML at Dayananda Sagar College of Engineering, Bengaluru.</p>
    <p>This immersive hackathon unites brilliant tech enthusiasts, visionary developers, and passionate change-makers to collaborate and craft breakthrough solutions for tomorrow's challenges.</p>
    </div>

    <div class="section">
        <h2>Hackathon Tracks</h2>
        <ul class="track-list">
          <li><strong>AI in Edge Computing</strong> - What if AI could process data instantly, right where it’s created? No cloud delays—just real-time automation, AI-powered smart devices and ultra-fast decision-making at the source. How will you build the future of edge intelligence?</li>
          <li><strong>AI in Defense & Disaster Response</strong> - How can AI act fast in crisis situations? Whether it’s predicting disasters, coordinating rescue missions, or making split-second decisions, AI has the power to save lives when every second counts. What will you build to make a difference?</li>
          <li><strong>AI in Healthcare</strong> - Can AI be a doctor's best assistant? Think big—early disease detection, virtual consultations that feel real or AI predicting life-threatening conditions before they happen. If you could build something that truly transforms healthcare, what would it be?</li>
          <li><strong>AI in Cyber Security</strong> - What if security was smarter, faster and always one step ahead? Imagine AI-powered systems detecting threats in real time, stopping cyberattacks before they happen and adapting on the fly—no delays, no vulnerabilities. The future of cybersecurity isn’t reactive—it’s proactive. How would you build it?</li>
        </ul>
      </div>

    <div class="event-details">
      <p><strong class="highlight">Event Dates:</strong> May 17th - 18th, 2025</p>
      <p><strong class="highlight">Mode:</strong> Offline, On-Campus at DSCE Bengaluru</p>
      <p><strong class="highlight">Duration:</strong> 24 Hours of Non-stop Innovation!</p>
    </div>

    <div class="section">
      <h2>🏆 Prize Pool (₹3,00,000+)</h2>
      <ul class="prize-list">
        <li><span class="prize-icon">🥇</span> <strong>Grand Prize:</strong> ₹70,000 <br /> <span style="color: #808080;">Additional ₹30,000 exclusively from Techmiya Solutions </span></li>
        <li><span class="prize-icon">🥈</span> <strong>First Runner-up:</strong> ₹50,000</li>
        <li><span class="prize-icon">🥉</span> <strong>Second Runner-up:</strong> ₹30,000</li>
      </ul>
      
      <div class="special-award">
        <h3>🎖 Special Recognition Awards</h3>
        <ul class="prize-list">
          <li><span class="prize-icon">🎯</span> <strong>SDG Innovators</strong></li>
          <li><span class="prize-icon">👩‍💻</span> <strong>Women in Tech</strong></li>
          <li><span class="prize-icon">🚀</span> <strong>Most Innovative Solution</strong></li>
          <li><span class="prize-icon">💼</span> <strong>Best Business Innovation</strong></li>
        </ul>
      </div>
    </div>

    <div class="section">
      <h2>🎁 Participant Benefits</h2>
      <ul class="benefit-list">
        <li><span class="benefit-icon">💼</span> <strong>Career Opportunities:</strong> Exclusive internships at industry-leading companies</li>
        <li><span class="benefit-icon">💡</span> <strong>Expert Guidance:</strong> One-on-one mentorship sessions with industry veterans</li>
        <li><span class="benefit-icon">🚀</span> <strong>Launch Your Startup:</strong> Incubation support and resources for top teams</li>
        <li><span class="benefit-icon">🎁</span> <strong>Take-Home Package:</strong> Premium swag, certificates, and networking opportunities</li>
      </ul>
    </div>

    <div class="cta-section">
      <a href="https://aventus-3.devfolio.co/" class="button" style="color: #000000;">REGISTER NOW ON DEVFOLIO</a>
    </div>

    <div class="invitation-box">
      <div class="pulse-border"></div>
      <i class="fas fa-graduation-cap invitation-icon"></i>
      <h3 class="invitation-title">Calling All University Students!</h3>
      <p class="invitation-text">Join us for an unforgettable experience where you can:</p>
      <ul class="invitation-features">
        <li>➜ Gain invaluable real-world exposure</li>
        <li>➜ Showcase your innovative skills</li>
        <li>➜ Network with industry leaders</li>
        <li>➜ Compete on a national platform</li>
      </ul>
    </div>

    <div class="cta-section">
    <a  style="color: #ffffff;" href="https://wa.me/?text=%2APrize%20Pool%3A%20%E2%82%B93%2C00%2C000%2A%0A%0ARegistrations%20are%20now%20open%20for%20Aventus%203.0%20%E2%80%93%202025%21%0ARegister%20before%20it%E2%80%99s%20too%20late%21%0A%0ARegister%20here%3A%20https%3A//aventus-3.devfolio.co/%0A%0AAventus%203.0%2C%20the%203rd%20edition%20of%20a%20national-level%2024%20hours%20hackathon%2C%20hosted%20by%20the%20Department%20of%20Artificial%20Intelligence%20and%20Machine%20Learning%2C%20Dayananda%20Sagar%20College%20of%20Engineering%20%28DSCE%29%20Bengaluru%20in%20collaboration%20with%20Techmiya%20Solutions%2C%20is%20here%21%21%21%0A%0ADate%3A%20May%2017th%E2%80%9318th%2C%202025%0AVenue%3A%20On-Campus%20at%20DSCE%2C%20Bengaluru%0ADuration%3A%2024%20Hours%0ATracks%3A%0A%E2%80%A2%20AI%20in%20Healthcare%0A%E2%80%A2%20AI%20in%20Cyber%20Security%0A%E2%80%A2%20AI%20in%20Edge%20Computing%0A%E2%80%A2%20AI%20in%20Defense%20%26%20Disaster%20Response%0A%0APrizes%3A%0A1st%20Prize%3A%20%E2%82%B91%2C00%2C000%0A2nd%20Prize%3A%20%E2%82%B950%2C000%0A3rd%20Prize%3A%20%E2%82%B930%2C000%0APlus%3A%20Special%20Category%20Awards%2C%20goodies%2C%20swags%2C%20and%20surprises%21%0A%0AVisit%20our%20Official%20Website%3A%0Ahttps%3A//hackaventus.com/%20for%20further%20details.%0A%0AFollow%20us%3A%0AInstagram%20-%20https%3A//www.instagram.com/hackaventus/%0ALinkedIn%20-%20https%3A//www.linkedin.com/showcase/aventus-dsce/%0ADiscord%20%E2%80%93%20https%3A//discord.com/invite/Mbb9bkdsCj%0A%0ALet%E2%80%99s%20innovate.%20Let%E2%80%99s%20disrupt.%20Let%E2%80%99s%20build.%0ASee%20you%20at%20Aventus%202025%21%0A%0AView%20Aventus%203.0%20brochure%20on%3A%20https%3A//drive.google.com/file/d/1bwUjQsDCVGVJzi8KbdEO740vumgluwYx/view%3Fusp%3Dsharing" class="whatsapp-button" style="color: white !important; text-decoration: none;"><img src="https://static.vecteezy.com/system/resources/thumbnails/016/716/480/small/whatsapp-icon-free-png.png" style="height: 1.5em; vertical-align: middle; margin-right: 5px;" /> SHARE ON WHATSAPP</a>
      
      <p style="margin-top: 15px; text-align: center; font-size: 14px;">Invite university students to participate and gain valuable exposure, real-world experience, and the opportunity to showcase their skills on a national level hackathon.</p>
    </div>


    <div class="footer">
      <p>Warm Regards,<br><strong>Team Aventus 3.0</strong><br>Department of AI & ML, DSCE Bengaluru</p>

<div>
   <a href="https://www.instagram.com/hackaventus/" target="_blank" style="color: white; text-decoration: none;">Instagram</a> <span> | </span>
   <a href="https://www.linkedin.com/showcase/aventus-dsce/" target="_blank" style="color: white; text-decoration: none;">LinkedIn</a> <span> | </span>
   <a href="https://discord.com/invite/Mbb9bkdsCj" target="_blank" style="color: white; text-decoration: none;">Discord</a>
 </div>
   </div>

  </div>
</body>
</html>
"""

# recipient_emails = ["chetan250204@gmail.com"]


recipient_emails = [
"principal@jssateb.ac.in", "principalubdt@gmail.com", "hvbyregowda@gmail.com", "principal@kssem.edu.in", "principal@sjce.ac.in",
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