MAX_MONTHS = 600


def money(amount):
    """100500000 -> 100.500.000đ."""
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_money(text):
    """Kiểm tra số tiền gửi."""
    text = text.strip()
    if not text.isdigit() or not 1000000 <= int(text) <= 10000000000:
        raise ValueError("Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000")
    return int(text)


def parse_rate(text):
    """Chuyển lãi suất sang điểm cơ bản."""
    message = "Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân"
    text = text.strip().replace(",", ".")
    whole, _, frac = text.partition(".")
    if not whole.isdigit() or len(frac) > 2 or (frac and not frac.isdigit()):
        raise ValueError(message)
    value = int(whole) * 100 + int((frac + "00")[:2])
    if value > 2000:
        raise ValueError(message)

    return value


def balance_after(principal, rate_bp, months):
    """Tính số dư sau n tháng bằng đệ quy."""
    # Trường hợp cơ sở
    if months == 0:
        return principal
    # Bước đệ quy
    interest = principal * rate_bp // 120000
    new_principal = principal + interest
    return balance_after(new_principal, rate_bp, months - 1)


def months_to_reach(principal, rate_bp, target, months=0):
    """Tìm số tháng để đạt mục tiêu bằng đệ quy."""
    # Trường hợp cơ sở 1: Đã đạt mục tiêu
    if principal >= target:
        return months
    # Trường hợp cơ sở 2: Đã đến giới hạn 600 tháng
    if months >= MAX_MONTHS:
        raise ValueError("Cần hơn 600 tháng để đạt mục tiêu")
    # Tính lãi một tháng
    interest = principal * rate_bp // 120000
    # Trường hợp cơ sở 3: Số dư không tăng
    if interest == 0:
        raise ValueError("Số dư không tăng, không bao giờ đạt mục tiêu")
    # Bước đệ quy
    new_principal = principal + interest
    return months_to_reach(
        new_principal,
        rate_bp,
        target,
        months + 1
    )


def yearly_table(principal, rate_bp, years):
    """Tạo bảng số dư cuối mỗi năm bằng đệ quy."""
    # Trường hợp cơ sở
    if years == 0:
        return []
    # Tính số dư sau một năm (12 tháng)
    new_principal = balance_after(principal, rate_bp, 12)
    # Bước đệ quy
    return [new_principal] + yearly_table(
        new_principal,
        rate_bp,
        years - 1
    )
