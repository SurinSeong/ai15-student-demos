# 질문: 튀김하고 남은 식용유는 어디에 버려요?
# PDF 8쪽의 안내를 수업용으로 줄인 문장입니다.

document = "이물질이 섞이지 않게 모아 전용수거함에 배출합니다."
draft = "이물질이 섞이지 않게 모아" # => user_prompt

# Document와 query를 동일 임베딩 모델을 통해 벡터화 시킨다. 이 둘의 유사도를 비교를 통해 유관한지를 파악한다.
# document: chunk & embedding
# query: 통째로 embedding

has_evidence = draft in document  # 초안과 같은 문구가 근거에 있나요?
has_location = "전용수거함" in draft  # 질문에서 물어본 장소가 있나요?
if has_evidence and has_location:
    print(draft)
else:
    print("답변 보류")


# self-rag
# 문서 검색이 잘되었는지에 대한 판단을 llm이 진행하는 것
# llm이 판단한 문서와 시스템 프롬프트 기반의 답변이 올바른지 판단하는 것도 llm이 판단할 수 있다.
