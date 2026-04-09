"""
Comprehensive Technical Skills Dictionary for Resume Screening.
Organized by domain — used for pattern-based skill extraction.
"""

SKILL_DATABASE = {
    # Programming Languages
    "programming_languages": [
        "python", "java", "javascript", "typescript", "c++", "c#", "c",
        "ruby", "go", "golang", "rust", "swift", "kotlin", "scala",
        "php", "perl", "r", "matlab", "dart", "lua", "shell",
        "bash", "powershell", "objective-c", "assembly", "vba",
        "html", "css", "sass", "less", "sql", "graphql"
    ],

    # Web Frameworks & Libraries
    "web_frameworks": [
        "react", "angular", "vue", "vue.js", "next.js", "nuxt.js",
        "django", "flask", "fastapi", "express", "express.js",
        "spring", "spring boot", "rails", "ruby on rails",
        "asp.net", ".net", "laravel", "svelte", "gatsby",
        "node.js", "nodejs", "deno", "jquery", "bootstrap",
        "tailwind", "tailwind css", "material ui", "chakra ui"
    ],

    # Data Science & ML
    "data_science": [
        "machine learning", "deep learning", "neural networks",
        "natural language processing", "nlp", "computer vision",
        "tensorflow", "pytorch", "keras", "scikit-learn", "sklearn",
        "pandas", "numpy", "scipy", "matplotlib", "seaborn",
        "plotly", "tableau", "power bi", "data visualization",
        "data analysis", "data mining", "data engineering",
        "feature engineering", "model training", "model deployment",
        "regression", "classification", "clustering", "reinforcement learning",
        "random forest", "gradient boosting", "xgboost", "lightgbm",
        "svm", "support vector machine", "decision tree",
        "convolutional neural network", "cnn", "recurrent neural network", "rnn",
        "transformer", "bert", "gpt", "llm", "large language model",
        "generative ai", "prompt engineering", "langchain",
        "hugging face", "opencv", "spacy", "nltk",
        "statistical analysis", "hypothesis testing", "a/b testing",
        "time series", "forecasting", "anomaly detection"
    ],

    # Cloud & DevOps
    "cloud_devops": [
        "aws", "amazon web services", "azure", "google cloud", "gcp",
        "docker", "kubernetes", "k8s", "terraform", "ansible",
        "jenkins", "ci/cd", "github actions", "gitlab ci",
        "linux", "unix", "ubuntu", "centos", "red hat",
        "nginx", "apache", "load balancing", "microservices",
        "serverless", "lambda", "ec2", "s3", "rds",
        "cloudformation", "helm", "prometheus", "grafana",
        "datadog", "splunk", "elk stack", "logstash"
    ],

    # Databases
    "databases": [
        "mysql", "postgresql", "postgres", "mongodb", "sqlite",
        "redis", "elasticsearch", "cassandra", "dynamodb",
        "oracle", "sql server", "mariadb", "firebase",
        "neo4j", "graph database", "couchdb", "influxdb",
        "snowflake", "bigquery", "redshift", "data warehouse",
        "etl", "data pipeline", "apache spark", "hadoop",
        "kafka", "airflow", "dbt"
    ],

    # Soft Skills & Business
    "soft_skills": [
        "leadership", "team management", "project management",
        "agile", "scrum", "kanban", "jira", "confluence",
        "communication", "problem solving", "critical thinking",
        "time management", "collaboration", "mentoring",
        "stakeholder management", "requirements gathering",
        "strategic planning", "decision making", "negotiation",
        "presentation", "public speaking", "technical writing"
    ],

    # Tools & Platforms
    "tools": [
        "git", "github", "gitlab", "bitbucket", "svn",
        "vs code", "visual studio", "intellij", "eclipse", "pycharm",
        "postman", "swagger", "figma", "sketch", "adobe xd",
        "photoshop", "illustrator", "salesforce", "sap",
        "slack", "trello", "asana", "notion", "monday.com",
        "excel", "google sheets", "word", "powerpoint"
    ],

    # Certifications & Standards
    "certifications": [
        "aws certified", "azure certified", "google certified",
        "pmp", "scrum master", "csm", "cissp", "ceh",
        "comptia", "ccna", "ccnp", "itil", "six sigma",
        "data engineer", "solutions architect", "developer associate"
    ]
}


def get_all_skills():
    """Returns a flat list of all skills across all categories."""
    all_skills = []
    for category_skills in SKILL_DATABASE.values():
        all_skills.extend(category_skills)
    return all_skills


def get_skills_by_category(category):
    """Returns skills for a specific category."""
    return SKILL_DATABASE.get(category, [])


def get_category_for_skill(skill):
    """Finds which category a skill belongs to."""
    skill_lower = skill.lower()
    for category, skills in SKILL_DATABASE.items():
        if skill_lower in skills:
            return category
    return "other"
