@router.get("/{member_id}", response_model=MemberDetail, summary="회원 상세")
def read_member(member_id: int, db: DbSession) -> MemberDetail:
    member = crud.get_member_with_items(db, member_id)
    if member is None or not member.is_active:
        raise HTTPException(status_code=404, detail="회원을 찾을 수 없습니다")
    return MemberDetail(
        id=member.id,
        name=member.name,
        created_at=member.created_at,
        watch_items=[w.item for w in member.watchlists],
    )
