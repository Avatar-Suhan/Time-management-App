# Time-management-App
This project was created during my OCR Computer Science NEA. It is intentionally kept simple due to most of the marks during the project being allocated to it's documentation. Despite not achieving some of it's initial objectives this project achieved a 100% of the marks possible due to the large documentation created with it, available on request.

<h3><b>NOTE: This program was created before AI was capable of programming effectively, each line was thus written by hand by me when I was in Year 12. Due to this, the GUI is a bit choppy</b></h3>
If you would like to run this program, simply press run in login.py
<h2>What does this program do?</h2>
<p>This is a simple program, made using tkinter, that acts as a personal time manager, with relevant dialogue boxes created within it's GUI to potentially include a team-management component. The user is greeted with a login page (below), which requires a username and password. The program keeps track of entered attempts, and is fully capable of locking the user out if needed.</p>

<img width="959" height="563" alt="image" src="https://github.com/user-attachments/assets/d09911ac-9f6f-4854-ad4d-460a5a456d14" />


<p>In it's current state, the user is then greeted with the following menu:</p>
<img width="959" height="565" alt="image" src="https://github.com/user-attachments/assets/927a8a55-a71c-4c18-bcf5-8ab295274722" />
<p>Due to the nature of the assessment criterion this NEA was based off, a lot ambitious features were planned, despite never being implemented. The only functional portion of this program is Time Management, clicking which leads to</p>
<img width="957" height="564" alt="image" src="https://github.com/user-attachments/assets/04b3b08e-96d7-4a57-bfd3-1d64b7ab3aea" />

<p>This calendar is fully capable of storing data about multiple tasks and multiple users, albeit by using a very bare-bones GUI.</p>

<h2>Some notes on the Encryption Algorithm</h2>
<p>The program uses an asymmetric encryption algorithm to store all of the available credentials in a 3NF Database, which is queried to recheck a user's entered credentials</p>
<p>The encryption algorithm itself works in a unique manner, wherein the same text can and usually will produce two completely different strings of varying text, each of which perfectly decrypts to produce the initial text. While a Hash Algorithm would have been far more suitable, this was created before I knew much of this method.</p>

<h2>Database used by program</h2>
<p>The following Entity-Relationship diagram displays my attempt at a 3NF Database. It was implemented into the program using SQlite3.</p>
<img width="455" height="214" alt="image" src="https://github.com/user-attachments/assets/f59c98fe-7acc-4ae5-bd24-0710404bebe8" />


<h2>Summary</h2>
<p>As you may gather, this program's priority was always the backend. It was created prior to my learning of Hash Tables or of the abundance of Python libraries out there that would have made the team management much easier to implement. It was further created to match a specific set of criterion that awarded simple GUI's, complex backend and more than anything a powerful documentation.</p>
