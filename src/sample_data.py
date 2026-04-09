"""
Sample Resume Data Generator for Resume Screening System.
Creates realistic sample resumes and job descriptions for testing.
"""

SAMPLE_RESUMES = [
    {
        "filename": "alice_johnson_resume.txt",
        "text": """
Alice Johnson
Senior Software Engineer
Email: alice.johnson@email.com | Phone: +1-555-0101 | LinkedIn: linkedin.com/in/alicejohnson

Summary
Experienced software engineer with 6 years of experience building scalable web applications
and microservices. Strong background in Python, cloud computing, and agile development.

Education
Master of Science in Computer Science - Stanford University, 2018
Bachelor of Science in Information Technology - UC Berkeley, 2016

Experience

Senior Software Engineer | Google | Jan 2021 - Present
- Designed and implemented RESTful APIs using Python and Django serving 10M+ daily requests
- Led migration of monolithic architecture to microservices using Docker and Kubernetes
- Implemented CI/CD pipelines using Jenkins and GitHub Actions
- Mentored team of 4 junior developers through code reviews and pair programming

Software Engineer | Amazon | Jun 2018 - Dec 2020
- Developed backend services using Python, Flask, and AWS Lambda
- Built data pipelines using Apache Spark and Kafka for real-time analytics
- Managed PostgreSQL and Redis databases handling 50TB+ of data
- Collaborated with cross-functional teams using Agile and Scrum methodology

Skills
Python, Django, Flask, FastAPI, JavaScript, React, Node.js, Docker, Kubernetes,
AWS, EC2, S3, Lambda, PostgreSQL, Redis, MongoDB, Git, GitHub Actions, Jenkins,
CI/CD, Machine Learning, TensorFlow, Agile, Scrum, REST APIs, Microservices,
Linux, SQL, GraphQL, Data Analysis

Certifications
AWS Certified Solutions Architect - Associate
Google Cloud Professional Data Engineer
"""
    },
    {
        "filename": "bob_smith_resume.txt",
        "text": """
Bob Smith
Data Scientist
Email: bob.smith@email.com | Phone: +1-555-0102 | GitHub: github.com/bobsmith

Summary
Data scientist with 4 years of experience in machine learning, statistical analysis,
and building predictive models. Passionate about transforming data into business decisions.

Education
Master of Science in Data Science - MIT, 2020
Bachelor of Science in Mathematics - University of Michigan, 2018

Experience

Data Scientist | Netflix | Mar 2021 - Present
- Built recommendation engine using collaborative filtering and deep learning
- Developed NLP models for content classification using BERT and transformers
- Created dashboards using Tableau and Power BI for executive reporting
- Performed A/B testing and statistical analysis to optimize user engagement

Junior Data Scientist | IBM | Jul 2020 - Feb 2021
- Trained classification models using scikit-learn and XGBoost
- Processed and cleaned large datasets using Pandas and NumPy
- Built data visualization reports using Matplotlib and Seaborn
- Implemented feature engineering pipelines for model improvement

Skills
Python, R, SQL, Machine Learning, Deep Learning, TensorFlow, PyTorch, Keras,
Scikit-learn, XGBoost, Pandas, NumPy, Matplotlib, Seaborn, Tableau, Power BI,
NLP, Natural Language Processing, BERT, Computer Vision, Statistical Analysis,
A/B Testing, Hypothesis Testing, Data Visualization, Apache Spark, Feature Engineering

Certifications
Google Certified Professional Data Engineer
IBM Data Science Professional Certificate
"""
    },
    {
        "filename": "carol_davis_resume.txt",
        "text": """
Carol Davis
Frontend Developer
Email: carol.davis@email.com | Location: New York, NY

Summary
Creative frontend developer with 3 years of experience building responsive and
accessible web applications. Strong eye for design and user experience.

Education
Bachelor of Science in Computer Science - NYU, 2021

Experience

Frontend Developer | Shopify | Aug 2021 - Present
- Built interactive UI components using React and TypeScript
- Implemented responsive designs with CSS, Sass, and Tailwind CSS
- Integrated REST APIs and GraphQL endpoints for dynamic data rendering
- Improved page load performance by 40% through code splitting and lazy loading

Intern Developer | Meta | May 2020 - Aug 2020
- Contributed to internal tools using React and JavaScript
- Wrote unit tests using Jest and React Testing Library
- Participated in design reviews and sprint planning

Skills
JavaScript, TypeScript, React, Vue.js, Next.js, HTML, CSS, Sass, Tailwind CSS,
Bootstrap, Material UI, Node.js, GraphQL, REST APIs, Git, GitHub, Figma,
Adobe XD, Jest, Webpack, Responsive Design, Accessibility, Web Performance

Certifications
Meta Frontend Developer Certificate
"""
    },
    {
        "filename": "david_kumar_resume.txt",
        "text": """
David Kumar
DevOps Engineer
Email: david.kumar@email.com | Phone: +1-555-0104

Summary
DevOps engineer with 5 years of experience in cloud infrastructure, automation,
and CI/CD pipeline management. Expertise in AWS, Docker, and Kubernetes.

Education
Bachelor of Technology in Computer Science - IIT Delhi, 2019

Experience

Senior DevOps Engineer | Microsoft | Jan 2022 - Present
- Managed cloud infrastructure on Azure and AWS for 200+ microservices
- Designed and maintained Kubernetes clusters handling 500K+ requests per minute
- Built infrastructure as code using Terraform and Ansible
- Implemented monitoring and alerting using Prometheus and Grafana

DevOps Engineer | Uber | Jun 2019 - Dec 2021
- Set up CI/CD pipelines using Jenkins, GitHub Actions, and GitLab CI
- Containerized applications using Docker and orchestrated with Kubernetes
- Managed databases including PostgreSQL, MongoDB, and Redis
- Implemented log aggregation using ELK Stack and Splunk

Skills
AWS, Azure, Google Cloud, Docker, Kubernetes, Terraform, Ansible, Jenkins,
GitHub Actions, GitLab CI, CI/CD, Linux, Ubuntu, Shell, Bash, Python,
Prometheus, Grafana, Datadog, ELK Stack, Splunk, Nginx, Load Balancing,
Microservices, Serverless, PostgreSQL, MongoDB, Redis, Infrastructure as Code

Certifications
AWS Certified DevOps Engineer - Professional
Certified Kubernetes Administrator (CKA)
"""
    },
    {
        "filename": "emma_wilson_resume.txt",
        "text": """
Emma Wilson
Machine Learning Engineer
Email: emma.wilson@email.com | GitHub: github.com/emmawilson

Summary
Machine learning engineer with 3 years of experience building and deploying ML models
at scale. Strong background in NLP and computer vision applications.

Education
Master of Science in Artificial Intelligence - Carnegie Mellon, 2022
Bachelor of Science in Computer Science - Georgia Tech, 2020

Experience

ML Engineer | OpenAI | Jun 2022 - Present
- Fine-tuned large language models for task-specific applications
- Built NLP pipelines using spaCy, NLTK, and Hugging Face transformers
- Deployed ML models using FastAPI, Docker, and AWS SageMaker
- Implemented prompt engineering techniques for generative AI applications

Research Assistant | Carnegie Mellon | Aug 2020 - May 2022
- Developed computer vision models using PyTorch and OpenCV
- Published research paper on transfer learning for medical image classification
- Built data augmentation pipelines for training dataset expansion

Skills
Python, Machine Learning, Deep Learning, NLP, Natural Language Processing,
Computer Vision, TensorFlow, PyTorch, Keras, Scikit-learn, spaCy, NLTK,
Hugging Face, Transformers, BERT, GPT, LLM, Large Language Model,
Generative AI, Prompt Engineering, LangChain, FastAPI, Docker, AWS,
OpenCV, Pandas, NumPy, Data Analysis, Model Training, Model Deployment,
Feature Engineering, Neural Networks, CNN, RNN, Git, Linux

Certifications
DeepLearning.AI TensorFlow Developer Certificate
"""
    }
]


SAMPLE_JOB_DESCRIPTIONS = {
    "python_backend": """
Job Title: Senior Python Backend Developer

We are looking for an experienced Python Backend Developer to join our engineering team.
You will be responsible for building and maintaining scalable web services and APIs.

Requirements:
- 4+ years of experience with Python
- Strong experience with Django or Flask web frameworks
- Experience with REST APIs and microservices architecture
- Proficiency in SQL and PostgreSQL
- Experience with Docker and Kubernetes
- Familiarity with AWS or Google Cloud
- Experience with CI/CD pipelines
- Strong understanding of Git and version control
- Agile/Scrum experience preferred
- Experience with Redis or caching solutions

Nice to Have:
- Experience with FastAPI
- Knowledge of GraphQL
- Machine Learning experience
- Experience with Apache Kafka
""",

    "data_scientist": """
Job Title: Data Scientist

We are seeking a talented Data Scientist to help us uncover insights from data
and build predictive models that drive business decisions.

Requirements:
- 3+ years of experience in data science or machine learning
- Strong proficiency in Python and R
- Experience with machine learning frameworks (scikit-learn, TensorFlow, PyTorch)
- Strong SQL skills for data querying
- Experience with data visualization tools (Tableau, Power BI, Matplotlib)
- Knowledge of statistical analysis and hypothesis testing
- Experience with NLP or Natural Language Processing
- Familiarity with deep learning and neural networks
- Experience with Pandas and NumPy for data manipulation
- Strong communication and presentation skills

Nice to Have:
- Experience with A/B testing
- Knowledge of Apache Spark for big data
- Experience with feature engineering
- Published research papers
""",

    "ml_engineer": """
Job Title: Machine Learning Engineer

Join our AI team to build and deploy state-of-the-art machine learning solutions
that power our products.

Requirements:
- 3+ years of experience in machine learning engineering
- Strong Python programming skills
- Experience with deep learning frameworks (PyTorch, TensorFlow, Keras)
- Experience with NLP, Natural Language Processing, and transformers
- Familiarity with LLM, large language models, and generative AI
- Experience with model deployment (Docker, FastAPI, AWS)
- Knowledge of computer vision and OpenCV
- Experience with spaCy or NLTK for text processing
- Strong understanding of neural networks (CNN, RNN)
- Experience with Git and Linux

Nice to Have:
- Experience with Hugging Face and prompt engineering
- Knowledge of LangChain
- Published ML research
- Experience with MLOps and model monitoring
"""
}


def get_sample_resumes():
    """Returns all sample resumes."""
    return SAMPLE_RESUMES


def get_sample_job_descriptions():
    """Returns all sample job descriptions."""
    return SAMPLE_JOB_DESCRIPTIONS


def get_job_description(role_key):
    """Returns a specific job description by key."""
    return SAMPLE_JOB_DESCRIPTIONS.get(role_key, "")
