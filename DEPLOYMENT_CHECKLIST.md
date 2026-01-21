# A2A Toolkit Deployment Checklist

Use this checklist to ensure successful deployment of the HAUL Framework Toolkit.

## Pre-Deployment Checklist

### Environment Setup
- [ ] Python 3.8+ installed and verified (`python3 --version`)
- [ ] pip package manager installed (`pip3 --version`)
- [ ] Git installed (if deploying from repository)
- [ ] Sufficient disk space (>100 MB recommended)
- [ ] Network access (for package installation)

### File Verification
- [ ] All toolkit files present:
  - [ ] `app.py` (main application)
  - [ ] `requirements.txt` (dependencies)
  - [ ] `README.md` (documentation)
  - [ ] `QUICKSTART.md` (quick start guide)
  - [ ] `run_toolkit.sh` (Unix/Mac launcher)
  - [ ] `run_toolkit.bat` (Windows launcher)
  - [ ] `.streamlit/config.toml` (configuration)

### Dependency Installation
- [ ] Requirements file reviewed
- [ ] Dependencies installed successfully:
  - [ ] Streamlit (>=1.28.0)
  - [ ] Pandas (>=2.0.0)
  - [ ] Plotly (>=5.17.0)
  - [ ] NumPy (>=1.24.0)
- [ ] No installation errors reported
- [ ] Version compatibility verified

## Local Deployment (Development)

### Quick Start Method
- [ ] Launcher script permissions set (`chmod +x run_toolkit.sh` on Unix/Mac)
- [ ] Virtual environment created successfully
- [ ] Dependencies installed in virtual environment
- [ ] Streamlit launches without errors
- [ ] Browser opens automatically to `http://localhost:8501`

### Manual Start Method
- [ ] Terminal/command prompt opened in toolkit directory
- [ ] Command `streamlit run app.py` executed
- [ ] Application starts without errors
- [ ] Accessible at `http://localhost:8501`

### Functionality Verification
- [ ] Home page loads successfully
- [ ] Sidebar navigation functional
- [ ] All 9 tools accessible:
  - [ ] Framework Explorer
  - [ ] Decision Boundary Calculator
  - [ ] Risk Assessment
  - [ ] Use Case Generator
  - [ ] Metrics Dashboard
  - [ ] Implementation Roadmap
  - [ ] Regulatory Compliance
  - [ ] Resources Hub

### Feature Testing
- [ ] Visualizations render correctly (Plotly charts)
- [ ] Interactive elements respond (sliders, dropdowns, buttons)
- [ ] Export functionality works (JSON, Markdown downloads)
- [ ] Session state persists during navigation
- [ ] No console errors in browser developer tools

## Internal Server Deployment

### Server Requirements
- [ ] Linux/Unix server (Ubuntu 20.04+ recommended)
- [ ] Python 3.8+ installed
- [ ] Firewall configured (port 8501 or custom)
- [ ] SSL certificate available (for HTTPS)
- [ ] Reverse proxy configured (nginx/Apache, optional)

### Installation Steps
- [ ] Repository cloned to server
- [ ] System user created (optional, for security)
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Systemd service created (for auto-start)
- [ ] Firewall rules added

### Systemd Service (Optional)
Create `/etc/systemd/system/a2a-toolkit.service`:
```ini
[Unit]
Description=HAUL Framework Toolkit
After=network.target

[Service]
Type=simple
User=a2a-user
WorkingDirectory=/opt/a2a-toolkit/toolkit
ExecStart=/opt/a2a-toolkit/toolkit/venv/bin/streamlit run app.py --server.port 8501
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

- [ ] Service file created
- [ ] Service enabled: `sudo systemctl enable a2a-toolkit`
- [ ] Service started: `sudo systemctl start a2a-toolkit`
- [ ] Service status verified: `sudo systemctl status a2a-toolkit`

### Network Configuration
- [ ] Port 8501 (or custom) opened in firewall
- [ ] Reverse proxy configured (if using nginx/Apache)
- [ ] SSL/TLS certificate installed (for HTTPS)
- [ ] DNS record created (e.g., a2a-toolkit.company.com)

### Security Hardening
- [ ] Non-root user for running service
- [ ] Firewall rules restricted to internal network
- [ ] SSL/TLS encryption enabled
- [ ] Authentication added (if required, via reverse proxy)
- [ ] Rate limiting configured (if needed)

## Cloud Deployment

### Streamlit Cloud Deployment
- [ ] GitHub repository created
- [ ] Toolkit files pushed to repository
- [ ] Streamlit Cloud account created
- [ ] Repository connected to Streamlit Cloud
- [ ] App deployed from `toolkit/app.py`
- [ ] Deployment successful
- [ ] Public URL verified

### Docker Deployment
- [ ] Dockerfile created (see example below)
- [ ] Docker image built successfully
- [ ] Container runs without errors
- [ ] Port mapping configured
- [ ] Volume mounts set (if needed for persistence)

Example Dockerfile:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

- [ ] Docker Compose file created (optional)
- [ ] Container orchestration configured (K8s, Docker Swarm, etc.)

### AWS/Azure/GCP Deployment
- [ ] Cloud platform account configured
- [ ] VM instance created (or serverless function)
- [ ] Security groups/firewall rules configured
- [ ] Load balancer set up (if needed)
- [ ] Auto-scaling configured (if needed)
- [ ] Monitoring enabled

## Post-Deployment Verification

### Smoke Testing
- [ ] Home page loads
- [ ] All navigation links work
- [ ] Sample workflow completed:
  - [ ] Risk Assessment tool
  - [ ] Decision Boundary Calculator
  - [ ] Export functionality
- [ ] No errors in application logs
- [ ] No errors in browser console

### Performance Testing
- [ ] Page load time acceptable (<3 seconds)
- [ ] Interactive elements responsive
- [ ] Large data sets handled (e.g., 1000 sample cases)
- [ ] Multiple concurrent users supported (if server deployment)
- [ ] Memory usage within limits

### User Acceptance Testing
- [ ] Test user accounts created (if authentication enabled)
- [ ] Stakeholders invited to test
- [ ] Feedback collected
- [ ] Critical issues documented
- [ ] Bug fixes prioritized

## Documentation

### User Documentation
- [ ] README.md accessible to users
- [ ] QUICKSTART.md shared with team
- [ ] Training materials prepared (if needed)
- [ ] Video walkthrough recorded (optional)
- [ ] FAQ document created

### Technical Documentation
- [ ] Architecture documented
- [ ] Configuration settings documented
- [ ] Backup/recovery procedures documented
- [ ] Monitoring setup documented
- [ ] Troubleshooting guide created

### Operational Documentation
- [ ] Deployment procedure documented
- [ ] Maintenance schedule defined
- [ ] Update procedure documented
- [ ] Rollback procedure tested
- [ ] On-call contacts identified

## Maintenance and Monitoring

### Regular Maintenance
- [ ] Update schedule established (monthly/quarterly)
- [ ] Dependency updates planned
- [ ] Security patches monitored
- [ ] Performance monitoring enabled
- [ ] Log rotation configured

### Monitoring Setup
- [ ] Application logs monitored
- [ ] Error tracking enabled (e.g., Sentry)
- [ ] Uptime monitoring configured (e.g., UptimeRobot)
- [ ] Performance metrics tracked
- [ ] Alerts configured for critical issues

### Backup and Recovery
- [ ] Configuration files backed up
- [ ] Backup schedule established
- [ ] Recovery procedure tested
- [ ] Disaster recovery plan documented

## User Training

### Training Materials
- [ ] Quick start guide distributed
- [ ] Tool-specific guides created
- [ ] Video tutorials prepared (optional)
- [ ] Training sessions scheduled

### User Support
- [ ] Support channel established (email, Slack, etc.)
- [ ] FAQ document maintained
- [ ] Issue tracking system set up
- [ ] Feedback mechanism created

## Compliance and Security

### Security Review
- [ ] Security assessment completed
- [ ] Vulnerabilities addressed
- [ ] Access controls implemented
- [ ] Data privacy reviewed
- [ ] Audit logging enabled (if required)

### Regulatory Compliance
- [ ] Internal IT policies reviewed
- [ ] Data handling procedures verified
- [ ] External compliance requirements checked
- [ ] Legal review completed (if needed)

## Launch Checklist

### Pre-Launch
- [ ] All testing completed
- [ ] Stakeholder approval obtained
- [ ] Communication plan ready
- [ ] Support team trained
- [ ] Rollback plan prepared

### Launch Day
- [ ] Deployment executed
- [ ] Smoke tests passed
- [ ] Users notified
- [ ] Monitoring active
- [ ] Support team on standby

### Post-Launch
- [ ] User feedback collected
- [ ] Issues tracked and resolved
- [ ] Performance monitored
- [ ] Success metrics tracked
- [ ] Post-mortem conducted (if needed)

## Troubleshooting

### Common Issues

**Issue:** Streamlit won't start
- [ ] Check Python version (3.8+)
- [ ] Verify dependencies installed
- [ ] Check port 8501 availability
- [ ] Review error logs

**Issue:** Visualizations not rendering
- [ ] Verify Plotly installed
- [ ] Check browser compatibility
- [ ] Clear browser cache
- [ ] Test in different browser

**Issue:** Slow performance
- [ ] Check server resources (CPU, RAM)
- [ ] Optimize data generation (reduce sample sizes)
- [ ] Enable Streamlit caching
- [ ] Review concurrent user load

**Issue:** Export downloads not working
- [ ] Check browser download settings
- [ ] Verify file permissions
- [ ] Test in different browser
- [ ] Check for popup blockers

## Success Criteria

Deployment is successful when:
- [ ] Application accessible to all intended users
- [ ] All 9 tools functional
- [ ] Export capabilities working
- [ ] Performance acceptable (page loads <3s)
- [ ] No critical errors
- [ ] User feedback positive
- [ ] Documentation complete
- [ ] Support processes established

## Sign-Off

**Deployment Completed By:** _____________________ **Date:** _____

**Tested By:** _____________________ **Date:** _____

**Approved By:** _____________________ **Date:** _____

**Notes:**
_____________________________________________________________
_____________________________________________________________
_____________________________________________________________

---

**Deployment Status:** [ ] Development [ ] Staging [ ] Production

**Next Review Date:** _____________

**Responsible Team:** _____________

---

*For questions or issues, contact: hj@himanshujoshi.ai*
