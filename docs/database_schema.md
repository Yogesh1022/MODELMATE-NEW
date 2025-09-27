# ModelMate Database Schema Documentation

## 📊 **Database Overview**
- **Database Name**: `sdlc_dashboard`
- **Database Type**: MongoDB (NoSQL Document Database)
- **Connection**: MongoDB Atlas / Local MongoDB Instance
- **Version**: MongoDB 5.0+

---

## 🏗️ **Collections Architecture**

### **1. Projects Collection** (`projects`)
**Purpose**: Stores domain-based project data with nested project arrays

```json
{
  "_id": "ObjectId",
  "title": "String - Domain title (e.g., 'Artificial Intelligence')",
  "description": "String - Detailed domain description",
  "version": "String - Schema version (e.g., '1.0')",
  "focus_domain": "String - Primary domain category",
  "subcategories": ["Array of Strings - Domain subcategories"],
  "ai_subcategories": {
    "machine_learning": {
      "supervised_learning": ["Classification", "Regression"],
      "unsupervised_learning": ["Clustering", "Dimensionality Reduction"]
    }
  },
  "projects": [
    {
      "id": "String - Unique project identifier",
      "name": "String - Project name",
      "category": "String - Project category",
      "description": "String - Project description",
      "idea": "String - Core project idea",
      "difficulty": "String - Beginner|Intermediate|Advanced",
      "estimated_duration": "String - Time estimate (e.g., '2-4 weeks')",
      "technologies": ["Array - Tech stack"],
      "tags": ["Array - Project tags"],
      "sdlc": {
        "requirements": "String - Requirements phase description",
        "design": "String - Design phase description", 
        "implementation": "String - Implementation phase description",
        "testing": "String - Testing phase description",
        "deployment": "String - Deployment phase description",
        "maintenance": "String - Maintenance phase description"
      },
      "diagrams": {
        "class": "String - Class diagram description",
        "sequence": "String - Sequence diagram description",
        "flowchart": "String - Flowchart description",
        "use_case": "String - Use case diagram description",
        "erd": "String - ERD description"
      },
      "created_by": "String - Creator identifier",
      "is_generated": "Boolean - AI generated flag",
      "source_prompt": "String - Original user prompt (if AI generated)",
      "created_at": "String - ISO timestamp",
      "updated_at": "String - ISO timestamp"
    }
  ],
  "total_projects": "Number - Count of projects in domain",
  "generated_at": "String - Domain generation timestamp",
  "ai_specialization": "Object - AI-specific metadata",
  "created_at": "Date - Document creation",
  "updated_at": "Date - Last modification"
}
```

**Indexes**:
```javascript
db.projects.createIndex({"title": "text", "description": "text"})
db.projects.createIndex({"focus_domain": 1})
db.projects.createIndex({"projects.category": 1})
db.projects.createIndex({"projects.name": "text"})
db.projects.createIndex({"created_at": -1})
```

---

### **2. Users Collection** (`users`)
**Purpose**: User authentication and profile management

```json
{
  "_id": "ObjectId",
  "email": "String - Unique user email (indexed)",
  "username": "String - Unique username (indexed)",
  "password": "String - Bcrypt hashed password",
  "role": "String - user|admin",
  "profile": {
    "first_name": "String - User first name",
    "last_name": "String - User last name",
    "avatar_url": "String - Profile picture URL",
    "bio": "String - User biography",
    "preferences": {
      "theme": "String - light|dark",
      "notifications": "Boolean - Notification preferences",
      "language": "String - Preferred language"
    }
  },
  "is_active": "Boolean - Account status",
  "email_verified": "Boolean - Email verification status",
  "last_login": "Date - Last login timestamp",
  "created_at": "Date - Account creation",
  "updated_at": "Date - Last profile update"
}
```

**Indexes**:
```javascript
db.users.createIndex({"email": 1}, {unique: true})
db.users.createIndex({"username": 1}, {unique: true})
db.users.createIndex({"created_at": -1})
db.users.createIndex({"is_active": 1})
```

---

### **3. Chat Responses Collection** (`chat_responses`)
**Purpose**: RAG system for storing AI chat responses and queries

```json
{
  "_id": "ObjectId",
  "query": "String - User query (text indexed)",
  "response": "String - AI response (text indexed)", 
  "embedding": ["Array of Numbers - Query embedding vector"],
  "usage_count": "Number - How many times this response was used",
  "context": "String - Additional context provided",
  "model_used": "String - AI model identifier",
  "response_time": "Number - Response time in milliseconds",
  "user_feedback": {
    "rating": "Number - 1-5 star rating",
    "helpful": "Boolean - Was response helpful",
    "comments": "String - User feedback comments"
  },
  "created_at": "Date - Response creation",
  "updated_at": "Date - Last usage update"
}
```

**Indexes**:
```javascript
db.chat_responses.createIndex({"query": "text", "response": "text"})
db.chat_responses.createIndex({"usage_count": -1})
db.chat_responses.createIndex({"created_at": -1})
db.chat_responses.createIndex({"model_used": 1})
```

---

### **4. Project Embeddings Collection** (`project_embeddings`)
**Purpose**: Vector embeddings for semantic project search

```json
{
  "_id": "ObjectId",
  "project_id": "String - Reference to project (indexed)",
  "domain": "String - Project domain (indexed)",
  "embedding_vector": ["Array of Numbers - Dense vector representation"],
  "embedding_model": "String - Model used for embedding generation",
  "vector_dimension": "Number - Embedding vector dimension",
  "metadata": {
    "project_name": "String - Cached project name",
    "categories": ["Array - Project categories"],
    "technologies": ["Array - Tech stack"]
  },
  "created_at": "Date - Embedding generation date"
}
```

**Indexes**:
```javascript
db.project_embeddings.createIndex({"project_id": 1})
db.project_embeddings.createIndex({"domain": 1})
db.project_embeddings.createIndex({"embedding_model": 1})
```

---

### **5. Research Papers Collection** (`research_papers`)
**Purpose**: Academic papers and research content for AI enhancement

```json
{
  "_id": "ObjectId",
  "title": "String - Paper title (text indexed)",
  "abstract": "String - Paper abstract (text indexed)",
  "authors": ["Array of Strings - Author names"],
  "topic": "String - Research topic (indexed)",
  "keywords": ["Array of Strings - Paper keywords"],
  "published_date": "Date - Publication date (indexed)",
  "journal": "String - Publication venue",
  "doi": "String - Digital Object Identifier",
  "url": "String - Paper URL",
  "content": "String - Full paper content",
  "citation_count": "Number - Number of citations",
  "relevance_score": "Number - Relevance to ModelMate domains",
  "created_at": "Date - Added to database",
  "updated_at": "Date - Last modification"
}
```

**Indexes**:
```javascript
db.research_papers.createIndex({"title": "text", "abstract": "text"})
db.research_papers.createIndex({"topic": 1})
db.research_papers.createIndex({"published_date": -1})
db.research_papers.createIndex({"authors": 1})
```

---

### **6. Chat History Collection** (`chat_history`)
**Purpose**: User chat session tracking and conversation history

```json
{
  "_id": "ObjectId",
  "user_id": "String - Reference to user (indexed)",
  "session_id": "String - Chat session identifier",
  "conversation": [
    {
      "timestamp": "Date - Message timestamp",
      "role": "String - user|assistant|system",
      "content": "String - Message content",
      "metadata": {
        "response_time": "Number - AI response time",
        "model_used": "String - AI model",
        "tokens_used": "Number - Token consumption"
      }
    }
  ],
  "session_start": "Date - Session start time",
  "session_end": "Date - Session end time", 
  "total_messages": "Number - Messages in session",
  "created_at": "Date - Session creation"
}
```

**Indexes**:
```javascript
db.chat_history.createIndex({"user_id": 1})
db.chat_history.createIndex({"session_start": -1})
db.chat_history.createIndex({"session_id": 1})
```

---

### **7. Paper Embeddings Collection** (`paper_embeddings`)
**Purpose**: Vector embeddings for research paper semantic search

```json
{
  "_id": "ObjectId",
  "paper_id": "String - Reference to research paper (indexed)",
  "topic": "String - Paper topic (indexed)",
  "embedding_vector": ["Array of Numbers - Dense vector representation"],
  "embedding_type": "String - title|abstract|content",
  "embedding_model": "String - Model used for generation",
  "vector_dimension": "Number - Embedding dimension",
  "created_at": "Date - Embedding creation date"
}
```

**Indexes**:
```javascript
db.paper_embeddings.createIndex({"paper_id": 1})
db.paper_embeddings.createIndex({"topic": 1})
db.paper_embeddings.createIndex({"embedding_type": 1})
```

---

## 🔧 **Database Configuration**

### **Connection Settings**
```python
# Database Configuration
MONGODB_URL = "mongodb://localhost:27017" # Local
# MONGODB_URL = "mongodb+srv://..." # Atlas Cloud
DATABASE_NAME = "sdlc_dashboard"
CONNECTION_TIMEOUT = 30000
MAX_POOL_SIZE = 50
```

### **Index Creation Script**
```javascript
// Run this script to create all indexes
use sdlc_dashboard;

// Users indexes
db.users.createIndex({"email": 1}, {unique: true});
db.users.createIndex({"username": 1}, {unique: true});
db.users.createIndex({"created_at": -1});

// Projects indexes
db.projects.createIndex({"title": "text", "description": "text"});
db.projects.createIndex({"focus_domain": 1});
db.projects.createIndex({"created_at": -1});

// Chat responses indexes
db.chat_responses.createIndex({"query": "text", "response": "text"});
db.chat_responses.createIndex({"usage_count": -1});
db.chat_responses.createIndex({"created_at": -1});

// Additional performance indexes...
```

---

## 📈 **Performance Considerations**

### **Query Optimization**
1. **Text Search**: Full-text indexes on searchable fields
2. **Date Queries**: Descending indexes on timestamp fields
3. **Foreign Keys**: Indexes on reference fields
4. **Composite Indexes**: Multi-field queries optimization

### **Storage Optimization**
1. **Document Size**: Keep documents under 16MB limit
2. **Embedding Vectors**: Consider dimensionality reduction
3. **Archive Strategy**: Move old chat history to archive collections
4. **Compression**: Enable MongoDB compression for storage efficiency

---

## 🔄 **Maintenance Scripts**

### **Data Cleanup**
```python
# Archive old chat history (older than 6 months)
def archive_old_chats():
    cutoff_date = datetime.utcnow() - timedelta(days=180)
    # Move to archive collection logic
```

### **Index Maintenance**
```python
# Rebuild indexes for performance
def rebuild_indexes():
    # Drop and recreate indexes logic
```

---

## 📋 **Schema Evolution**

### **Version History**
- **v1.0**: Initial schema with basic collections
- **v1.1**: Added embedding collections for AI features  
- **v1.2**: Enhanced user profiles and chat history
- **v1.3**: Added research papers integration

### **Migration Scripts**
Location: `docs/migrations/`
- `v1.0_to_v1.1.py` - Add embedding collections
- `v1.1_to_v1.2.py` - Enhance user schema
- `v1.2_to_v1.3.py` - Add research papers

---

## 🛡️ **Security Considerations**

### **Data Protection**
1. **Password Hashing**: Bcrypt with salt rounds
2. **Sensitive Data**: Encrypt PII fields
3. **Access Control**: Role-based permissions
4. **Audit Logging**: Track data modifications

### **Backup Strategy**
1. **Daily Backups**: Automated MongoDB dumps
2. **Point-in-Time Recovery**: Enable oplog
3. **Cross-Region**: Replica sets for disaster recovery
4. **Testing**: Regular backup restoration tests