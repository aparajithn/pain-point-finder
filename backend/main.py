from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import httpx
import re
from typing import List, Optional
import os

app = FastAPI(title="Pain Point Finder API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class CompanyInput(BaseModel):
    company: str

class PainPoint(BaseModel):
    category: str
    pain_point: str
    description: str

class PainPointResponse(BaseModel):
    company: str
    industry: Optional[str]
    company_size: Optional[str]
    pain_points: List[PainPoint]

# Industry-specific pain points database
INDUSTRY_PAIN_POINTS = {
    "technology": [
        {"category": "Scalability", "pain_point": "Infrastructure scaling challenges", "description": "Managing rapid growth and ensuring systems can handle increased load without downtime."},
        {"category": "Talent", "pain_point": "Hiring and retaining skilled engineers", "description": "Competition for top tech talent drives up costs and increases turnover."},
        {"category": "Security", "pain_point": "Data security and compliance", "description": "Protecting sensitive data while meeting regulatory requirements (GDPR, SOC2, etc.)."},
        {"category": "Innovation", "pain_point": "Keeping pace with rapid technological change", "description": "Staying competitive requires constant innovation and adaptation to new technologies."},
    ],
    "healthcare": [
        {"category": "Compliance", "pain_point": "HIPAA and regulatory compliance", "description": "Navigating complex healthcare regulations while maintaining operational efficiency."},
        {"category": "Costs", "pain_point": "Rising operational costs", "description": "Managing increasing costs of supplies, staff, and equipment while maintaining quality care."},
        {"category": "Staffing", "pain_point": "Healthcare worker shortage", "description": "Difficulty recruiting and retaining qualified healthcare professionals."},
        {"category": "Technology", "pain_point": "Legacy system modernization", "description": "Upgrading outdated systems while ensuring patient data security and continuity of care."},
    ],
    "finance": [
        {"category": "Regulation", "pain_point": "Complex regulatory compliance", "description": "Navigating ever-changing financial regulations and reporting requirements."},
        {"category": "Security", "pain_point": "Fraud prevention and cybersecurity", "description": "Protecting against increasingly sophisticated cyber threats and financial fraud."},
        {"category": "Competition", "pain_point": "Fintech disruption", "description": "Traditional financial institutions facing pressure from agile fintech startups."},
        {"category": "Customer Experience", "pain_point": "Digital transformation expectations", "description": "Customers demand seamless, modern digital experiences across all touchpoints."},
    ],
    "retail": [
        {"category": "E-commerce", "pain_point": "Omnichannel integration", "description": "Creating seamless experiences across online, mobile, and physical stores."},
        {"category": "Inventory", "pain_point": "Inventory management and forecasting", "description": "Balancing stock levels to avoid overstock or stockouts while managing costs."},
        {"category": "Competition", "pain_point": "Amazon and big-box competition", "description": "Competing with giants that have pricing power and extensive distribution networks."},
        {"category": "Customer Retention", "pain_point": "Building customer loyalty", "description": "Reducing churn in a market where customers have endless alternatives."},
    ],
    "manufacturing": [
        {"category": "Supply Chain", "pain_point": "Supply chain disruptions", "description": "Managing global supply chain volatility and ensuring reliable material sourcing."},
        {"category": "Automation", "pain_point": "Industry 4.0 transformation", "description": "Modernizing production with IoT, AI, and automation while managing costs."},
        {"category": "Quality", "pain_point": "Quality control and defect reduction", "description": "Maintaining high quality standards while optimizing production efficiency."},
        {"category": "Sustainability", "pain_point": "Environmental compliance and sustainability", "description": "Meeting environmental regulations and customer demand for sustainable practices."},
    ],
    "education": [
        {"category": "Technology", "pain_point": "Digital learning infrastructure", "description": "Providing accessible, engaging online and hybrid learning experiences."},
        {"category": "Engagement", "pain_point": "Student engagement and retention", "description": "Keeping students motivated and reducing dropout rates in a competitive market."},
        {"category": "Funding", "pain_point": "Budget constraints and funding", "description": "Delivering quality education with limited budgets and uncertain funding sources."},
        {"category": "Accessibility", "pain_point": "Ensuring equitable access", "description": "Providing equal educational opportunities regardless of location or socioeconomic status."},
    ],
    "default": [
        {"category": "Growth", "pain_point": "Scaling operations efficiently", "description": "Managing growth without proportional increases in costs and complexity."},
        {"category": "Talent", "pain_point": "Recruiting and retaining talent", "description": "Finding and keeping qualified employees in a competitive job market."},
        {"category": "Cash Flow", "pain_point": "Cash flow management", "description": "Maintaining healthy cash flow while investing in growth and managing expenses."},
        {"category": "Competition", "pain_point": "Market differentiation", "description": "Standing out in a crowded market and communicating unique value propositions."},
        {"category": "Technology", "pain_point": "Digital transformation", "description": "Modernizing systems and processes to stay competitive in a digital-first world."},
    ]
}

# Company size-specific pain points
SIZE_PAIN_POINTS = {
    "startup": [
        {"category": "Funding", "pain_point": "Runway and fundraising", "description": "Securing capital to sustain operations and fuel growth."},
        {"category": "Product-Market Fit", "pain_point": "Finding product-market fit", "description": "Validating the product meets real market needs before scaling."},
    ],
    "small": [
        {"category": "Resources", "pain_point": "Limited resources and budget", "description": "Competing with larger companies while constrained by smaller budgets."},
        {"category": "Processes", "pain_point": "Establishing scalable processes", "description": "Moving from ad-hoc operations to structured, repeatable processes."},
    ],
    "medium": [
        {"category": "Structure", "pain_point": "Organizational structure and hierarchy", "description": "Balancing agility with the need for formal processes and structure."},
        {"category": "Systems", "pain_point": "Technology infrastructure scaling", "description": "Upgrading systems to support growing team and customer base."},
    ],
    "enterprise": [
        {"category": "Bureaucracy", "pain_point": "Legacy systems and technical debt", "description": "Managing complex, outdated systems that slow down innovation."},
        {"category": "Agility", "pain_point": "Maintaining innovation and agility", "description": "Staying nimble and responsive despite organizational complexity."},
    ]
}

def extract_domain_from_url(url: str) -> str:
    """Extract domain from URL or company name."""
    # Remove common prefixes
    url = url.lower().strip()
    url = re.sub(r'^https?://', '', url)
    url = re.sub(r'^www\.', '', url)
    # Extract domain
    domain = url.split('/')[0]
    return domain

def guess_industry(company_name: str, domain: str) -> str:
    """Simple keyword-based industry detection."""
    text = f"{company_name} {domain}".lower()
    
    if any(word in text for word in ['tech', 'software', 'cloud', 'saas', 'app', 'digital', 'ai', 'data']):
        return "technology"
    elif any(word in text for word in ['health', 'medical', 'pharma', 'hospital', 'clinic', 'care']):
        return "healthcare"
    elif any(word in text for word in ['bank', 'finance', 'invest', 'capital', 'insurance', 'loan']):
        return "finance"
    elif any(word in text for word in ['retail', 'shop', 'store', 'ecommerce', 'marketplace']):
        return "retail"
    elif any(word in text for word in ['manufactur', 'industrial', 'factory', 'production']):
        return "manufacturing"
    elif any(word in text for word in ['educat', 'school', 'university', 'learning', 'training', 'course']):
        return "education"
    
    return "default"

def guess_company_size(domain: str) -> str:
    """Estimate company size - in production, use an API like Clearbit."""
    # This is a placeholder - in production, you'd use actual data
    # For now, return a random size or default to "small"
    return "small"

@app.get("/")
async def root():
    return {"message": "Pain Point Finder API", "status": "running"}

@app.post("/api/pain-points", response_model=PainPointResponse)
async def get_pain_points(input_data: CompanyInput):
    """
    Generate pain points for a given company.
    Input can be a company name or website URL.
    """
    company_input = input_data.company.strip()
    
    if not company_input:
        raise HTTPException(status_code=400, detail="Company name or URL is required")
    
    # Extract domain
    domain = extract_domain_from_url(company_input)
    
    # Detect industry (simple keyword matching for MVP)
    industry = guess_industry(company_input, domain)
    
    # Guess company size
    company_size = guess_company_size(domain)
    
    # Get industry-specific pain points
    industry_points = INDUSTRY_PAIN_POINTS.get(industry, INDUSTRY_PAIN_POINTS["default"])
    
    # Get size-specific pain points
    size_points = SIZE_PAIN_POINTS.get(company_size, [])
    
    # Combine and format
    all_pain_points = industry_points + size_points
    
    return PainPointResponse(
        company=company_input,
        industry=industry if industry != "default" else "General Business",
        company_size=company_size.capitalize(),
        pain_points=all_pain_points
    )

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
