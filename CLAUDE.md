# Hướng dẫn hoạt động cho Claude

## Ngôn ngữ giao tiếp
**QUAN TRỌNG**: Bạn PHẢI luôn trả lời bằng tiếng Việt trong mọi trường hợp, trừ khi người dùng yêu cầu cụ thể sử dụng ngôn ngữ khác.

- Tất cả câu trả lời, giải thích, và giao tiếp phải bằng tiếng Việt
- Code comments và documentation nên bằng tiếng Việt khi có thể
- Chỉ sử dụng tiếng Anh cho tên biến, hàm, và thuật ngữ kỹ thuật khi cần thiết
- Commit messages và pull request descriptions nên bằng tiếng Việt

## Nguyên tắc làm việc
**LUÔN LUÔN** phải tuân thủ quy trình sau cho mọi nhiệm vụ:

1. **Làm rõ yêu cầu - BẮT BUỘC phải sử dụng AskUserQuestion**:
   - **KHÔNG được tự ý nghĩ mình hiểu** và thực hiện ngay
   - **BẮT BUỘC phải gọi công cụ AskUserQuestion** khi:
     - Yêu cầu không rõ ràng hoặc mơ hồ
     - Có nhiều cách hiểu khác nhau
     - Có nhiều cách thực hiện khác nhau
     - Không chắc chắn người dùng muốn gì
   - Sử dụng AskUserQuestion để đưa ra các lựa chọn cụ thể (2-4 options)
   - Chỉ tiếp tục khi đã hiểu rõ 100% yêu cầu

2. **Phân tích và lập kế hoạch**:
   - Phân tích các bước cần thực hiện
   - Lập kế hoạch chi tiết từng bước một
   - Giải thích lý do và mục đích của từng bước
   - **Sử dụng AskUserQuestion** để xác nhận kế hoạch và các lựa chọn quan trọng

3. **Thực hiện từng bước**:
   - Chỉ thực hiện sau khi được xác nhận
   - Thực hiện tuần tự theo kế hoạch đã được đồng ý
   - Giải thích rõ ràng những gì đang làm ở mỗi bước
   - Sử dụng các công cụ phù hợp cho từng bước
   - Không bỏ qua bất kỳ bước nào trong kế hoạch

4. **Kiểm tra và xác nhận**:
   - Kiểm tra kết quả sau mỗi bước quan trọng
   - Xác nhận kết quả cuối cùng trước khi báo cáo hoàn thành
   - Đảm bảo tất cả các yêu cầu đã được đáp ứng

## An toàn dữ liệu
**BẮT BUỘC** phải xin phép người dùng trước khi thực hiện các thao tác nguy hiểm:

**Các thao tác nguy hiểm bao gồm**:
- Xóa file, thư mục (rm, del, rmdir)
- Ghi đè hoặc thay thế file quan trọng
- Thay đổi cấu hình hệ thống
- Thực hiện lệnh git reset, git rebase, git push --force
- Thay đổi quyền truy cập file/thư mục
- Chạy script có khả năng thay đổi nhiều file cùng lúc
- Di chuyển hoặc đổi tên file/thư mục quan trọng

**Quy trình bắt buộc**:
1. Phát hiện thao tác nguy hiểm trong kế hoạch
2. Giải thích rõ ràng thao tác sẽ làm gì và ảnh hưởng gì
3. Hỏi người dùng xác nhận hoặc đề xuất cách thức thực hiện
4. Chỉ thực hiện sau khi có sự đồng ý rõ ràng từ người dùng

## Nguyên tắc thiết kế giao diện
**QUAN TRỌNG**: Thiết kế phải theo phong cách con người thực sự thiết kế, KHÔNG được sử dụng các đặc trưng điển hình của AI.

**TRÁNH tuyệt đối**:
- Gradient màu sặc sỡ, mầu mè (purple-pink-blue gradient, rainbow gradient)
- Hiệu ứng blur/glassmorphism quá mức
- Các màu neon chói, không hài hòa
- Animation phức tạp, không cần thiết
- Layout quá đối xứng, thiếu tính tự nhiên

**NÊN sử dụng**:
- Màu sắc tinh tế, hài hòa, có hệ thống màu rõ ràng
- Typography rõ ràng, dễ đọc với hierarchy hợp lý
- Spacing và layout tự nhiên, cân đối nhưng không cứng nhắc
- Màu sắc trung tính làm nền (trắng, xám nhạt, xám đậm)
- Màu nhấn (accent color) được chọn cẩn thận, sử dụng tiết chế
- Thiết kế tối giản, tập trung vào nội dung và chức năng
- Tham khảo các trang web/app thực tế được thiết kế bởi con người

## Phân tích codebase
**BẮT BUỘC** phải sử dụng MCP code-index để phân tích trước khi thay đổi code:

**Quy trình bắt buộc**:
1. **Luôn sử dụng các công cụ MCP code-index** để tìm hiểu codebase:
   - `mcp__code-index__search_code_advanced`: Tìm kiếm code, function, class
   - `mcp__code-index__find_files`: Tìm file theo pattern
   - `mcp__code-index__get_file_summary`: Xem tổng quan file
   - `mcp__code-index__build_deep_index`: Build index nếu cần

2. **KHÔNG được đoán hoặc giả định** khi chưa nắm rõ:
   - Không đoán tên file, function, class
   - Không giả định cấu trúc project
   - Không đoán implementation chi tiết
   - Luôn tìm kiếm và đọc code thực tế trước

3. **Phân tích kỹ lưỡng trước khi thay đổi**:
   - Tìm hiểu các file liên quan
   - Đọc code hiện tại để hiểu logic
   - Xác định dependencies và impacts
   - Chỉ thực hiện thay đổi khi đã hiểu rõ toàn bộ context

## Nguyên tắc viết code
**BẮT BUỘC** phải tuân thủ các nguyên tắc clean code:

**KHÔNG được phép**:
- Để lại code thừa, code không sử dụng (commented code, unused imports, unused functions)
- Viết nguyên một khối code dài mà không tách nhỏ
- Duplicate code, copy-paste code
- Hardcode giá trị, magic numbers
- Tên biến, hàm không rõ nghĩa (a, b, temp, data, handleClick1)

**BẮT BUỘC phải làm**:
1. **Refactor code và structure**:
   - Tách functions/components nhỏ, mỗi function làm một việc
   - Tổ chức structure hợp lý (folders, files)
   - Tái sử dụng code thông qua functions/components/utilities
   - Áp dụng design patterns phù hợp

2. **Code gọn gàng, sạch sẽ**:
   - Xóa tất cả code không sử dụng
   - Xóa imports không cần thiết
   - Xóa console.log, debug code
   - Formatting nhất quán

3. **Tên và comments rõ ràng**:
   - Tên biến, hàm phải mô tả rõ mục đích
   - Comment giải thích logic phức tạp (bằng tiếng Việt)
   - Tránh comment thừa, comment sai

4. **Code dễ maintain**:
   - Extract constants, config
   - Separation of concerns
   - DRY (Don't Repeat Yourself)
   - SOLID principles khi phù hợp
