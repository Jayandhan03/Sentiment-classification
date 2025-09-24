# Part C – Short Answer (Reasoning)

**1. If you only had 200 labeled replies, how would you improve the model without collecting thousands more?**  
I would use data augmentation techniques such as paraphrasing, back-translation, or synonym replacement to expand the dataset artificially. Additionally, leveraging transfer learning by fine-tuning a pre-trained transformer like DistilBERT can help the model generalize better with limited data.

**2. How would you ensure your reply classifier doesn’t produce biased or unsafe outputs in production?**  
I would carefully audit training data for biased or sensitive content and implement filtering or post-processing rules. Regular evaluation on diverse and representative test sets, combined with monitoring in production, ensures outputs remain safe and fair.

**3. Suppose you want to generate personalized cold email openers using an LLM. What prompt design strategies would you use to keep outputs relevant and non-generic?**  
Include specific context in the prompt, such as recipient name, role, company, and previous interactions. Add clear instructions about tone, length, and format, and provide examples or constraints to reduce generic outputs while keeping personalization high.
