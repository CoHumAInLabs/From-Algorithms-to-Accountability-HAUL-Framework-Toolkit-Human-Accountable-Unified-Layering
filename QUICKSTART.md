# Quick Start Guide

Get up and running with the HAUL Framework Toolkit in 5 minutes.

## Prerequisites

Ensure you have:
- Python 3.8+ installed
- pip package manager
- Terminal/command line access

## Installation

### Step 1: Download the Toolkit

```bash
# If using Git
git clone https://github.com/himanshujoshi/A2AHILT.git
cd A2AHILT/toolkit

# Or download and extract the ZIP file, then navigate to toolkit folder
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- Streamlit (web app framework)
- Pandas (data handling)
- Plotly (visualizations)
- NumPy (computations)

### Step 3: Launch the Toolkit

```bash
streamlit run app.py
```

The toolkit will open automatically in your browser at `http://localhost:8501`.

## First Steps

### Scenario 1: Evaluating an Existing AI System

**Goal:** Determine if your AI system needs A2A governance

1. Click **"✅ Risk Assessment"** in the sidebar
2. Answer the 12 questions about your system
3. Click **"Calculate Risk Score"**
4. Review your risk level and recommendations
5. Download the assessment report (JSON)

**Time:** 5-10 minutes

### Scenario 2: Implementing Governance for a New System

**Goal:** Create an implementation plan for your AI system

1. Start with **"✅ Risk Assessment"** (see Scenario 1)
2. Click **"🎯 Decision Boundary Calculator"**
   - Select your domain
   - Set confidence thresholds
   - Visualize decision zones
   - Download configuration
3. Click **"📝 Use Case Generator"**
   - Select your domain and use case
   - Configure parameters
   - Generate template
   - Download implementation guide
4. Click **"🗺️ Implementation Roadmap"**
   - Configure organization details
   - Generate roadmap
   - Download timeline

**Time:** 20-30 minutes

### Scenario 3: Understanding the Framework

**Goal:** Learn about A2A principles and research

1. Start at **"🏠 Home"** to see framework overview
2. Click **"📊 Framework Explorer"**
   - Read about each principle
   - Explore temporal layers
   - Review research findings
3. Click **"📚 Resources"**
   - Review research papers
   - Explore code examples
   - Check regulatory guidance

**Time:** 30-60 minutes

## Common Tasks

### Export a Decision Boundary Configuration

1. Navigate to **"🎯 Decision Boundary Calculator"**
2. Configure thresholds
3. Click **"Download Configuration (JSON)"**
4. Use in your monitoring system

### Generate a Use Case Template

1. Navigate to **"📝 Use Case Generator"**
2. Select domain and use case
3. Configure decision frequency and reversibility
4. Click **"Generate Use Case Template"**
5. Click **"Download Use Case Template (Markdown)"**
6. Adapt for your documentation

### Check Regulatory Compliance

1. Navigate to **"⚖️ Regulatory Compliance"**
2. Select jurisdictions and domains
3. Review applicable regulations
4. Check compliance items
5. Click **"Download Compliance Report (Markdown)"**

### Build an Implementation Roadmap

1. Navigate to **"🗺️ Implementation Roadmap"**
2. Configure organization details
3. Click **"Generate Roadmap"**
4. Review Gantt chart and tasks
5. Click **"Download Roadmap (Markdown)"**

## Tips for Success

### For First-Time Users

- **Start Simple:** Begin with the Risk Assessment tool
- **Explore Examples:** Review built-in domain templates (Healthcare, Banking, Retail)
- **Export Often:** Download configurations and templates for your documentation
- **Iterate:** Use the tools multiple times as your understanding grows

### For Team Collaboration

- **Share Exports:** Download JSON/Markdown files to share with colleagues
- **Run Workshops:** Use the toolkit in live sessions to build consensus
- **Customize Templates:** Adapt exported templates to your organization's needs
- **Track Progress:** Use exported roadmaps in project management tools

### For Researchers

- **Explore Research Tab:** Review the 32+ citations in the Resources section
- **Use for Studies:** Generate templates for empirical validation studies
- **Contribute Back:** Share your findings with the A2A community
- **Cite Properly:** Use the provided citation format

## Troubleshooting

### Installation Issues

**Problem:** `pip install` fails

**Solution:**
```bash
# Try upgrading pip first
pip install --upgrade pip

# Then install requirements
pip install -r requirements.txt
```

**Problem:** Streamlit won't start

**Solution:**
```bash
# Check if Streamlit is installed
streamlit --version

# If not installed
pip install streamlit

# Try running with full path
python -m streamlit run app.py
```

### Browser Issues

**Problem:** Toolkit doesn't open in browser

**Solution:**
- Manually navigate to `http://localhost:8501`
- Try a different browser (Chrome, Firefox, Safari)
- Check if port 8501 is already in use

**Problem:** Visualizations not displaying

**Solution:**
- Ensure Plotly is installed: `pip install plotly`
- Clear browser cache
- Try incognito/private browsing mode

### Performance Issues

**Problem:** Toolkit is slow

**Solution:**
- Close other browser tabs
- Reduce number of sample cases in Decision Boundary Calculator
- Use a more powerful machine for large simulations

## Next Steps

### After Quick Start

1. **Customize for Your Domain:** Adapt templates to your specific use case
2. **Integrate Exports:** Use downloaded configurations in your systems
3. **Deploy Internally:** Host the toolkit on your internal network
4. **Train Your Team:** Conduct workshops using the toolkit
5. **Monitor Progress:** Track implementation using exported roadmaps

### Advanced Usage

- **API Integration:** Programmatically call toolkit functions
- **Custom Dashboards:** Build monitoring dashboards using exported configs
- **Automated Reports:** Generate compliance reports on schedule
- **Research Studies:** Use toolkit for empirical governance research

## Getting Help

### Resources

- **README.md:** Comprehensive documentation
- **Framework Documentation:** See `/framework/` folder in main repository
- **Research Papers:** Cited in Resources tab of toolkit

### Contact

- **Email:** hj@himanshujoshi.ai
- **Issues:** Submit on GitHub
- **Community:** Join discussions (coming soon)

## What's Next?

The toolkit will help you:

✓ Assess AI systems for governance needs
✓ Design human-in-the-loop architectures
✓ Define decision boundaries and escalation protocols
✓ Generate domain-specific implementation plans
✓ Monitor governance metrics
✓ Ensure regulatory compliance

**Ready to build accountable AI systems?** Start exploring the toolkit now!

---

*For detailed information, see the full [README.md](README.md)*
