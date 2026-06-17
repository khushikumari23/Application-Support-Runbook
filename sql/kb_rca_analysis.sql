-- Application Support Knowledge Base and RCA Analysis
-- Load common_support_issues.csv into a table named support_knowledge_base.

-- 1. Count KB articles by status
SELECT
  kb_status,
  COUNT(*) AS article_count
FROM support_knowledge_base
GROUP BY kb_status
ORDER BY article_count DESC;

-- 2. Count issues by priority
SELECT
  priority,
  COUNT(*) AS issue_count
FROM support_knowledge_base
GROUP BY priority
ORDER BY issue_count DESC;

-- 3. Find high-priority articles that are still in draft
SELECT
  issue_id,
  issue_category,
  priority,
  kb_status,
  escalation_team
FROM support_knowledge_base
WHERE priority IN ('High', 'Critical')
  AND kb_status = 'Draft';

-- 4. Support ownership by escalation team
SELECT
  escalation_team,
  COUNT(*) AS owned_articles
FROM support_knowledge_base
GROUP BY escalation_team
ORDER BY owned_articles DESC;

-- 5. Knowledge base gap analysis
SELECT
  issue_category,
  priority,
  sla_target_hrs,
  kb_status
FROM support_knowledge_base
WHERE kb_status <> 'Published'
ORDER BY priority, issue_category;

-- 6. SLA target by issue category
SELECT
  issue_category,
  priority,
  sla_target_hrs
FROM support_knowledge_base
ORDER BY sla_target_hrs ASC;
