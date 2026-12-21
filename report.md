\# CS-117 Open-Ended Lab Report

\## Campus Computer Lab Help Desk



\*\*Name:\*\* \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  

\*\*Roll Number:\*\* \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  

\*\*Class:\*\* 2K26-CS16  



\*\*Note:\*\* All records and examples used in this project are fictional.



\---



\## 1. Design and Implementation



The project is divided into small components to make it easier to develop, test, and maintain.



\### 1.1 Help Desk Web Page

The help desk page uses HTML, CSS, and an SVG logo. It provides basic information and instructions for students who need to report computer lab problems. A simple static webpage was sufficient because the page mainly provides information and does not require a database or complex framework.



\### 1.2 Device Records and Database

The device records were cleaned using `clean\_data.py`. A separate script, `build\_db.py`, imports the cleaned CSV data into an SQLite database. SQLite was selected because it stores the database in a single file and does not require a separate database server.



\### 1.3 Backup Estimator

The `backup\_estimator.py` program calculates backup storage requirements and estimated upload time. A separate `read\_number()` function validates user input and rejects zero, negative, and non-numeric values.



Additional features include calculating multiple backup copies and displaying a warning when less than 10% of the available storage remains.



\### 1.4 Version Control

Git and GitHub are used to manage the project files and track changes. The main branch is intended to contain stable work, while the additional backup-copies feature was developed separately.



\---



\## 2. Help Desk Web Page and HTTP Requests



The webpage was tested using Python's local HTTP server.



\*\*Server command:\*\*

`python -m http.server 8000`



\*\*Webpage address:\*\* `http://localhost:8000`



\### 2.1 Network Request Results



| Requested Resource | HTTP Status | Explanation |

|---|---|---|

| `/` | 200 OK | The requested webpage exists and was successfully returned by the server. |

| `/ticket-status.html` | 404 Not Found | The resource does not exist. This request was deliberately generated using the link on the webpage. |



\### 2.2 Successful Request (200 OK)



!\[Successful HTTP request](screenshots/task1\_200\_success.png)



\### 2.3 Missing Resource (404 Not Found)



!\[Missing resource HTTP request](screenshots/task1\_404\_missing\_resource.png)



\### 2.4 Why Does a 404 Error Not Mean the Server Is Down?



A 404 status means that the server is running and has received the request, but the requested resource cannot be found at that address.



If the server were unavailable, the browser would show a connection error, such as "This site can't be reached", rather than receiving an HTTP status code.



\---



\## 3. Device Records and Database



\### 3.1 Data Cleaning Decisions



The original CSV file contained inconsistent formatting, duplicate records, and a missing value. The following corrections were made:



| Problem Identified | Cleaning Decision | Reason |

|---|---|---|

| Extra spaces in ` desktop ` | Removed leading and trailing spaces. | Ensures consistent values. |

| Inconsistent capitalization | Converted device types and statuses to Title Case. | Makes SQL searches consistent. |

| Duplicate device ID `D203` | Kept the record with status `Repair` and removed the duplicate. | Device IDs must be unique. |

| Missing status | The duplicate rule resolved the missing status in this dataset. Other missing statuses are assigned `Unknown`. | Avoids guessing missing information. |



\### 3.2 Cleaning Results



\- Original records: \*\*7\*\*

\- Cleaned records: \*\*6\*\*

\- Output file: `devices\_clean.csv`

\- Database file: `devices.db`

\- Database table: `devices`



\### 3.3 SQL Queries and Results



\*\*Query 1: Which devices need repair?\*\*



```sql

SELECT device\_id, device\_type, assigned\_to

FROM devices

WHERE status = 'Repair';

```



\*\*Result:\*\*



| Device ID | Device Type | Assigned To |

|---|---|---|

| D203 | Printer | Lab A |

| D206 | Desktop | Bilal |



\*\*Query 2: How many devices of each type are available?\*\*



```sql

SELECT device\_type, COUNT(\*) AS total

FROM devices

GROUP BY device\_type

ORDER BY total DESC, device\_type;

```



\*\*Result:\*\*



| Device Type | Total |

|---|---:|

| Desktop | 2 |

| Laptop | 2 |

| Printer | 1 |

| Router | 1 |



\*\*Query 3: Which devices are active or spare?\*\*



```sql

SELECT device\_id, device\_type, status, assigned\_to

FROM devices

WHERE status IN ('Active', 'Spare')

ORDER BY device\_type, device\_id;

```



\*\*Result:\*\*



| Device ID | Device Type | Status | Assigned To |

|---|---|---|---|

| D202 | Desktop | Active | Sara |

| D201 | Laptop | Active | Ali |

| D204 | Laptop | Active | Hina |

| D205 | Router | Spare | Store |



\### 3.4 SQL Screenshot



!\[SQL queries screenshot](screenshots/task2\_sql\_queries.png)



\---



\## 4. Backup Estimator Program



The backup estimator calculates the total storage required for files and estimates the time needed to upload them.



\### 4.1 Formulas Used



\*\*Storage conversion:\*\*



`1 GB = 1024 MB`



\*\*Upload time:\*\*



`Time (seconds) = (Total size in MB × 8) / Upload speed in Mbps`



\### 4.2 Additional Features



The program includes:



1\. Multiple backup copy calculations.

2\. A low-storage warning when less than 10% of available storage remains.

3\. Input validation to reject zero, negative, and non-numeric values.



\### 4.3 Program Testing



| Test Case | Input Summary | Expected Result | Actual Result |

|---|---|---|---|

| Normal test | 3 files: 500, 1500, 250 MB; 10 GB; 100 Mbps; 2 copies | 4500 MB required; 360 seconds total; backup fits. | Same as expected. |

| Invalid input | Invalid values `0`, `-5`, `abc`, followed by 100 and 200 MB; 1 GB; 100 Mbps; 1 copy | Invalid values rejected; 300 MB total; 24 seconds; backup fits. | Same as expected. |

| Low-storage warning | 4000 and 5000 MB; 9 GB; 50 Mbps; 1 copy | 9000 MB required; 1440 seconds; backup fits, but warning appears. | Same as expected. |

| Backup does not fit | 2048 MB; 1 GB; 8 Mbps; 1 copy | Backup does not fit in available storage. | Same as expected. |

| Multiple copies | 500 and 500 MB; 2 GB; 100 Mbps; 2 copies | 2000 MB required; 160 seconds total; backup fits. | Same as expected. |



\### 4.4 Normal Test



!\[Normal test screenshot](screenshots/task3\_normal\_test.png)



\### 4.5 Invalid Input Test



!\[Invalid input screenshot](screenshots/task3\_invalid\_input.png)



\### 4.6 Low-Storage Warning Test



!\[Low storage screenshot](screenshots/task3\_low\_space.png)



\### 4.7 Multiple Backup Copies Test



!\[Multiple copies screenshot](screenshots/task3\_multiple\_copies.png)



\### 4.8 Backup Does Not Fit Test



!\[Backup does not fit screenshot](screenshots/task3\_does\_not\_fit.png)



\---



\## 5. Cloud Computing and Virtual Machine Plan



\### 5.1 Proposed Setup



| Environment | Proposed Use | Reason |

|---|---|---|

| Local computer | Working copies of the database, CSV files, Python scripts, and local webpage. | Fast access and works without internet. |

| Cloud services | Backup copy of records and GitHub repository. | Provides off-site backup and version history. |

| Virtual machine | Ubuntu Linux VM for testing Linux-only tools. | Provides an isolated environment for experiments. |



\### 5.2 Cloud Service Models



| Service | Service Model | Reason |

|---|---|---|

| Google Drive or OneDrive | SaaS | Provides a ready-to-use cloud storage application. |

| GitHub | SaaS | Provides a ready-to-use platform for version control and collaboration. |

| GitHub Pages | PaaS | Provides a platform to host the static help desk webpage. |

| Cloud-hosted Ubuntu VM | IaaS | Provides a virtual machine whose operating system is managed by the user. |



\### 5.3 File-sharing test



\- Fictional file shared: `devices\_clean.csv`

\- Cloud service used: Google Drive (NUST account)

\- Sharing permission: Anyone with the link — Viewer (view-only)

\- Time access was granted: 21 December 2026, approximately 5:50 PM

\- Time access was removed: 21 December 2026, approximately 5:55 PM



\*\*Evidence:\*\*

\- Access granted: `screenshots/task5\_access\_granted.png`

\- Access removed: `screenshots/task5\_access\_removed.png`



\### 5.4 Security Risks and Mitigation



| Potential Risk | Mitigation |

|---|---|

| Records may be lost if the lab computer fails. | Maintain a cloud backup and periodically test restoration. |

| Files may be shared with unauthorized people. | Share files with named users using view-only permissions and review access regularly. |

| A stolen password may expose cloud records. | Use a strong, unique password and enable two-factor authentication. |



\---



\## 6. Problem Faced and Possible Improvements



During development, I had to check that the backup estimator included all the required features. I found that the initial version did not calculate multiple backup copies or display a low-storage warning. I updated the program to include both features and tested them separately to verify the results.



In the future, I would improve the estimator by allowing it to read file sizes directly from a folder. I would also improve the help desk webpage so that submitted problem reports could be stored in the database.



\---



\## 7. Optional Challenge: Troubleshooting Webpage Access



If a classmate cannot open the webpage, the following checks can help identify the problem:



1\. \*\*Network connection:\*\* Check whether both computers are connected to the same network.

2\. \*\*IP address:\*\* `localhost` refers only to the computer being used. A classmate should use the hosting computer's IP address instead.

3\. \*\*Server status:\*\* Confirm that `python -m http.server 8000` is still running.

4\. \*\*HTTP status:\*\* Check the response code. A 200 response means the resource was returned successfully, a 404 means the requested resource was not found, and a 403 means access is forbidden.



A connection or firewall problem should be investigated if the browser receives no response at all.



\---



\## Conclusion



This project demonstrates how basic web technologies, data cleaning, SQL, Python programming, version control, cloud services, and virtual machines can work together to address a university computer lab's needs.



