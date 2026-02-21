# Pain Point Finder

A web application that helps B2B sales teams identify prospect pain points for more effective outreach.

## Problem

Sales teams struggle to identify prospect pain points, particularly when lacking detailed information or an ideal customer profile (ICP). This leads to ineffective cold outreach and generic sales pitches.

## Solution

Pain Point Finder analyzes a company's name or website URL and generates a list of potential pain points based on:
- Industry classification
- Company size
- Common challenges in their sector

## Features

- 🎯 **Industry-Specific Insights**: Tailored pain points for Technology, Healthcare, Finance, Retail, Manufacturing, Education, and more
- ⚡ **Lightning Fast**: Get instant results without manual research
- 💼 **Size-Aware**: Different challenges for startups, small businesses, medium companies, and enterprises
- 🎨 **Clean UI**: Modern, responsive interface built with Next.js and Tailwind CSS

## Tech Stack

### Frontend
- **Next.js 14** (App Router)
- **TypeScript**
- **Tailwind CSS**
- **Deployed on**: Vercel

### Backend
- **Python FastAPI**
- **Industry classification engine**
- **Deployed on**: Render

## Getting Started

### Prerequisites
- Node.js 18+ (for frontend)
- Python 3.9+ (for backend)

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the server:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create a `.env.local` file:
```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
```

4. Run the development server:
```bash
npm run dev
```

The app will be available at `http://localhost:3000`

## API Endpoints

### POST `/api/pain-points`

Generate pain points for a company.

**Request Body:**
```json
{
  "company": "salesforce.com"
}
```

**Response:**
```json
{
  "company": "salesforce.com",
  "industry": "technology",
  "company_size": "enterprise",
  "pain_points": [
    {
      "category": "Scalability",
      "pain_point": "Infrastructure scaling challenges",
      "description": "Managing rapid growth..."
    }
  ]
}
```

## Deployment

### Frontend (Vercel)

```bash
cd frontend
vercel --prod
```

Set environment variable in Vercel:
- `NEXT_PUBLIC_API_URL`: Your backend API URL

### Backend (Render)

1. Create a new Web Service on Render
2. Connect your GitHub repository
3. Set the following:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python main.py`
   - **Environment Variable**: `PORT=10000` (Render default)

## Future Enhancements

- [ ] Integration with Clearbit API for real company data
- [ ] Web scraping for company-specific insights
- [ ] LinkedIn integration for deeper prospect research
- [ ] Save and export pain point reports
- [ ] Team collaboration features
- [ ] Chrome extension for quick lookups

## License

MIT

## Author

Built with ❤️ for sales teams everywhere
