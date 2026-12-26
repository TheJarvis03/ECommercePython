# E-commerce Python API

RESTful API cho hệ thống thương mại điện tử, xây dựng bằng FastAPI và MongoDB. Đây là dự án minh họa cho chuyên đề “Xây dựng RESTful API với Python”, học phần Kỹ thuật lập trình.

## Chức năng

- Đăng ký, đăng nhập, xác thực bằng JWT.
- Xem hồ sơ cá nhân.
- Admin: xem danh sách người dùng (tìm kiếm, lọc, phân trang), xem chi tiết, khóa hoặc mở khóa tài khoản.

## Công nghệ

Python 3.13, FastAPI, Pydantic, Uvicorn, MongoDB, PyMongo.

## Cài đặt

Yêu cầu: đã cài Python, Git và MongoDB (MongoDB đang chạy).

```powershell
git clone https://github.com/TheJarvis03/ECommercePython.git
cd ECommercePython
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Trên macOS/Linux, kích hoạt môi trường ảo bằng `source venv/bin/activate`.

Nếu PowerShell chặn lệnh kích hoạt, chạy `Set-ExecutionPolicy -Scope Process RemoteSigned` rồi thử lại.

## Cấu hình

Kiểm tra chuỗi kết nối MongoDB và khóa bí mật JWT trong cấu hình của dự án trước khi chạy. Cơ sở dữ liệu sử dụng là `ecommerce_db`. Không đưa mật khẩu hoặc khóa bí mật lên Git.

## Chạy ứng dụng

```powershell
uvicorn app.main:app --reload
```

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs

Tùy chọn `--reload` chỉ dùng khi phát triển.

## Sử dụng

1. Mở Swagger UI.
2. Đăng ký tài khoản bằng `POST /api/auth/register`:

```json
{
  "fullName": "Nguyen Van A",
  "email": "a@example.com",
  "password": "MatKhau@123",
  "phone": "0900000000"
}
```

3. Đăng nhập bằng `POST /api/auth/login` với `email` và `password`, sau đó sao chép `accessToken`.
4. Bấm **Authorize**, nhập token, rồi gọi các API cần đăng nhập.

### Tạo tài khoản Admin

Đăng ký một tài khoản, sau đó đổi vai trò trong `mongosh`:

```javascript
use ecommerce_db
db.users.updateOne({ email: "a@example.com" }, { $set: { role: "admin" } })
```

## Danh sách API

| Phương thức | Đường dẫn | Mô tả | Quyền |
|---|---|---|---|
| POST | `/api/auth/register` | Đăng ký | Công khai |
| POST | `/api/auth/login` | Đăng nhập, nhận JWT | Công khai |
| GET | `/api/auth/me` | Người dùng hiện tại | Đã đăng nhập |
| GET | `/api/users/me` | Hồ sơ cá nhân | Đã đăng nhập |
| GET | `/api/users` | Danh sách người dùng | Admin |
| GET | `/api/users/{user_id}` | Chi tiết người dùng | Admin |
| PATCH | `/api/users/{user_id}/status` | Khóa hoặc mở khóa | Admin |

Tham số của `GET /api/users`: `page` (từ 1), `limit` (1–100), `keyword`, `role`, `is_active`.

Ví dụ: `/api/users?page=1&limit=10&role=customer&is_active=true`

Dữ liệu gửi cho API khóa hoặc mở khóa:

```json
{ "isActive": false }
```

## Cấu trúc thư mục

```
app/
├── controllers/    # Điều phối và định dạng phản hồi
├── dependencies/   # Xác thực, kết nối database
├── models/         # Cấu trúc dữ liệu
├── routes/         # Khai báo endpoint
├── schemas/        # Kiểm tra dữ liệu đầu vào
├── services/       # Xử lý nghiệp vụ
└── main.py
```

## Nhóm thực hiện (Nhóm 11)

- Nguyễn Văn Lộc (nhóm trưởng)
- Đỗ Thanh Vũ
- Trần Long Nhật
- Trần Nhật Vũ

Giảng viên hướng dẫn: TS. Phạm Thành Trung
