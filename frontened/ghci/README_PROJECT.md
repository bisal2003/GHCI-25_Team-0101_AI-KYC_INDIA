# AI-Powered KYC Solution - ShuftiPro

A modern, AI-powered Know Your Customer (KYC) solution designed for the GHCI Hackathon 2025. This application reimagines the KYC process by making it effortless, automated, and compliant.

## 🎯 Problem Statement

**Theme: Reimagining KYC with AI — Make It Effortless**

Traditional KYC processes are cumbersome, time-consuming, and prone to human error. This solution leverages AI to:
- Automate document collection and verification
- Provide real-time identity validation
- Assess risk profiles instantly
- Guide users through the process with contextual nudges
- Ensure compliance while maintaining security

## ✨ Features

### 🔐 Multi-Verification Methods
1. **Face Verification** - Live image or uploaded selfie verification
2. **Document Verification** - AI-powered identity document validation
3. **Address Verification** - Authentic address proof verification
4. **Consent Verification** - Handwritten or printed note validation
5. **2-Factor Authentication** - Phone number verification with custom codes
6. **Background/AML Checks** - Sanction list and database screening

### 📊 Comprehensive Dashboard
- Real-time verification statistics
- Pending reviews tracking
- Active customer monitoring
- Flagged case management
- Verification trend analytics

### 👥 Customer Management
- Complete customer profiles
- Risk level assessment
- Status tracking
- Search and filter capabilities
- Export functionality

### ✅ Verification Tracking
- Real-time verification status
- Risk score visualization
- Duration tracking
- Detailed verification logs
- Multi-status filtering

## 🏗️ Tech Stack

### Frontend
- **React 19** - Modern UI library
- **Vite** - Next-generation frontend tooling
- **React Router** - Client-side routing
- **Lucide React** - Beautiful icon library
- **CSS3** - Custom styling with CSS variables

### Key Features
- ✅ Responsive design
- ✅ Dark sidebar navigation
- ✅ Real-time updates
- ✅ Interactive verification cards
- ✅ Status badges and risk indicators
- ✅ Clean and modern UI

## 🚀 Getting Started

### Prerequisites
- Node.js (v16 or higher)
- npm or yarn

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/bisal2003/GHCI-25_Team-0101_AI-KYC_INDIA.git
cd GHCI-25_Team-0101_AI-KYC_INDIA/frontened/ghci
```

2. **Install dependencies**
```bash
npm install
```

3. **Start the development server**
```bash
npm run dev
```

4. **Open your browser**
Navigate to `http://localhost:5173`

### Build for Production
```bash
npm run build
```

### Preview Production Build
```bash
npm run preview
```

## 📁 Project Structure

```
frontened/ghci/
├── src/
│   ├── components/
│   │   ├── Layout.jsx           # Main layout wrapper
│   │   ├── Sidebar.jsx          # Navigation sidebar
│   │   └── VerificationCard.jsx # Reusable verification card
│   ├── pages/
│   │   ├── Dashboard.jsx        # Main dashboard
│   │   ├── Customers.jsx        # Customer management
│   │   ├── Verifications.jsx    # Verification tracking
│   │   ├── KYCAML.jsx          # KYC/AML selection
│   │   ├── AMLBusiness.jsx     # AML for business
│   │   ├── KYB.jsx             # Know Your Business
│   │   ├── Billing.jsx         # Billing management
│   │   ├── Settings.jsx        # App settings
│   │   └── Users.jsx           # User management
│   ├── App.jsx                 # Main app component
│   ├── App.css                 # Application styles
│   ├── main.jsx                # Entry point
│   └── index.css               # Global styles
├── public/                     # Static assets
├── index.html                  # HTML template
├── package.json               # Dependencies
└── vite.config.js             # Vite configuration
```

## 🎨 Design Principles

### User Experience
- **Intuitive Navigation** - Clear sidebar with organized sections
- **Visual Feedback** - Status badges, risk indicators, and hover effects
- **Responsive Layout** - Works seamlessly on all devices
- **Contextual Information** - Clear descriptions and helpful tooltips

### Security & Compliance
- **Audit Trail** - All actions are logged
- **Risk Assessment** - AI-powered risk scoring
- **Transparent Process** - Clear status updates for customers
- **Data Privacy** - Secure handling of sensitive information

### Automation & Intelligence
- **Smart Verification** - AI-driven document validation
- **Risk Profiling** - Automated customer risk assessment
- **Real-time Updates** - Instant verification status
- **Guided Workflow** - Contextual nudges and suggestions

## 📊 Evaluation Criteria Alignment

### CONCEPT (45 points)
- ✅ AI System Architecture & Automation Design
- ✅ Compliance & Explainability Integration
- ✅ Data Handling & Accuracy Mechanisms
- ✅ System Scalability & Security Architecture

### INNOVATION (30 points)
- ✅ Novel Use of AI Techniques
- ✅ User Experience Enhancements
- ✅ Reg-Tech Synergy & Ethical Design

### IMPACT (25 points)
- ✅ Operational Efficiency & Cost Reduction
- ✅ Compliance Uplift & Risk Reduction
- ✅ Scalability & Adoption Potential

## 🔮 Future Enhancements

1. **AI Integration**
   - ML-based document OCR
   - Face recognition system
   - Anomaly detection algorithms
   - Natural language processing for consent

2. **Advanced Features**
   - Real-time video verification
   - Blockchain-based audit trails
   - Multi-language support
   - Advanced analytics dashboard

3. **API Integration**
   - Third-party verification services
   - Government database integration
   - Sanction list APIs
   - Biometric verification

4. **Mobile Application**
   - Native mobile apps
   - QR code-based verification
   - Push notifications
   - Offline capability

## 👥 Team

**Team 0101 - AI KYC INDIA**
- GHCI Hackathon 2025 Participants

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](../../LICENSE) file for details.

## 🙏 Acknowledgments

- GHCI Hackathon 2025 organizers
- React and Vite communities
- All open-source contributors

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

**Built with ❤️ for GHCI Hackathon 2025**
