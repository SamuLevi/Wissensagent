# DeviceHub Enrollment for All Laptops  
**Date:** 2023-10-09  
**Author:** Arjun Patel – Platform / SRE Lead  

---

## Overview  
All company laptops must be enrolled in **DeviceHub** to enforce security standards across the fleet. Enrollment activates disk encryption and mandatory screen-lock policies, ensuring compliance with our data-protection guidelines.

## What Happens on Enrollment  

| Feature | Description |
|---------|-------------|
| **Disk Encryption** | Full-disk encryption is enabled automatically. Data is unreadable without the user’s credentials. |
| **Screen Lock** | A screen-lock timer is set (5 min idle) and requires the corporate password to unlock. |
| **Policy Enforcement** | DeviceHub pushes the latest compliance policies and reports status to the central dashboard. |

## Deadline  
All laptops must be enrolled **by 31 October 2023**. Devices not enrolled after this date will be flagged and may lose network access.

## Enrollment Steps (On-Site Employees)  

1. Open the **DeviceHub** client (pre-installed on all corporate laptops).  
2. Sign in with your corporate credentials.  
3. Follow the on-screen prompts to complete the enrollment wizard.  
4. Restart the machine when prompted.  

## Remote Colleagues – Guided Enrollment  

A step-by-step guide is available in the **Handbook** under *Device Management → DeviceHub Enrollment*.  
The guide includes:

* Download link for the DeviceHub client (if missing).  
* Instructions to run the enrollment script via SSH.  
* Troubleshooting tips and a contact point for the Platform team.  

Please follow the guide and complete enrollment before the deadline.  

## Support  

If you encounter any issues, open a ticket in **Dealbook CRM** (Category: IT → Device Management) or reach out directly to the Platform/SRE channel on **Parley**.  

---

*Thank you for helping keep Wartio’s devices secure.*
