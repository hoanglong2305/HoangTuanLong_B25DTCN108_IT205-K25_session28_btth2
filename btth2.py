import abc

class BaseLesson(abc.ABC):
    platform_name = "Rikkei Academy LMS"
    base_completion_points = 10

    def __init__(self, lesson_code: str, title: str):
        if not self.validate_lesson_code(lesson_code):
            raise ValueError("Mã bài học không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng LMS.")
        
        self._lesson_code = lesson_code
        self._title = title.strip().upper()
        self.__duration_minutes = 0

    @property
    def lesson_code(self):
        return self._lesson_code

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value: str):
        self._title = value.strip().upper()

    @property
    def duration_minutes(self):
        return self.__duration_minutes

    def set_duration(self, minutes: float):
        if minutes <= 0:
            raise ValueError("Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0.")
        self.__duration_minutes = minutes

    @abc.abstractmethod
    def calculate_completion_score(self):
        pass

    @abc.abstractmethod
    def update_content(self, new_data):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseLesson):
            return NotImplemented
        return self.duration_minutes + other.duration_minutes

    def __lt__(self, other):
        if not isinstance(other, BaseLesson):
            return NotImplemented
        return self.duration_minutes < other.duration_minutes

    @staticmethod
    def validate_lesson_code(lesson_code: str) -> bool:
        if len(lesson_code) != 10:
            return False
        if not lesson_code.startswith("LMS"):
            return False
        if not lesson_code[3:].isdigit():
            return False
        return True

    @classmethod
    def update_base_points(cls, new_points: int):
        if new_points <= 0:
            raise ValueError("Điểm cơ sở không được nhỏ hơn hoặc bằng 0.")
        cls.base_completion_points = new_points

class VideoLesson(BaseLesson):
    def __init__(self, lesson_code: str, title: str, video_quality: str = "1080p"):
        super().__init__(lesson_code, title)
        self.video_quality = video_quality
        self.view_count = 0

    def calculate_completion_score(self):
        return self.base_completion_points + (self.duration_minutes * 0.5)

    def update_content(self, new_data: dict):
        if "video_quality" in new_data:
            self.video_quality = new_data["video_quality"]
        if "title" in new_data:
            self.title = new_data["title"]

    def play_video(self):
        self.view_count += 1

class CodingChallenge(BaseLesson):
    def __init__(self, lesson_code: str, title: str, number_of_testcases: int = 5, difficulty_multiplier: float = 1.5):
        super().__init__(lesson_code, title)
        if number_of_testcases <= 0:
            raise ValueError("Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0.")
        self.number_of_testcases = number_of_testcases
        self.difficulty_multiplier = difficulty_multiplier

    def calculate_completion_score(self):
        return self.base_completion_points * self.number_of_testcases * self.difficulty_multiplier

    def update_content(self, new_data: dict):
        if "number_of_testcases" in new_data:
            num = new_data["number_of_testcases"]
            if num <= 0:
                raise ValueError("Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0.")
            self.number_of_testcases = num

class HybridAssessment(VideoLesson, CodingChallenge):
    def __init__(self, lesson_code: str, title: str, video_quality: str = "1080p", number_of_testcases: int = 5, difficulty_multiplier: float = 1.5):
        BaseLesson.__init__(self, lesson_code, title)
        self.video_quality = video_quality
        self.view_count = 0
        if number_of_testcases <= 0:
            raise ValueError("Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0.")
        self.number_of_testcases = number_of_testcases
        self.difficulty_multiplier = difficulty_multiplier

    def calculate_completion_score(self):
        video_score = self.base_completion_points + (self.duration_minutes * 0.5)
        return video_score * self.number_of_testcases * self.difficulty_multiplier

    def update_content(self, new_data: dict):
        VideoLesson.update_content(self, new_data)
        CodingChallenge.update_content(self, new_data)

class AWSS3StorageService:
    def upload_lesson(self, lesson: BaseLesson):
        print(f"[Hệ thống AWS S3]: Đang khởi tạo luồng băng thông kết nối tới LMS...")
        print("Xác thực dịch vụ bằng Duck Typing thành công!")
        print(f"Hệ thống lưu trữ đám mây đã upload toàn bộ tài nguyên của bài học {lesson.lesson_code} lên cụm máy chủ an toàn.")

class GoogleCloudStorageService:
    def upload_lesson(self, lesson: BaseLesson):
        print(f"[Google Cloud Storage]: Đang thiết lập kênh mã hóa dữ liệu với {lesson.platform_name}...")
        print("Xác thực dịch vụ bằng Duck Typing thành công!")
        print(f"Toàn bộ dữ liệu của bài học [{lesson.title}] đã đồng bộ hóa thành công trên GCP.")

def sync_to_cloud(cloud_service, lesson):
    try:
        cloud_service.upload_lesson(lesson)
    except AttributeError:
        print("Lỗi hệ thống: Dịch vụ lưu trữ đám mây không hợp lệ hoặc chưa ký kết chứng chỉ API liên thông.")

def main():
    lessons = []
    current_lesson = None

    try:
        sample_lesson = VideoLesson("LMS0099999", "KHOI TAO FRAMEWORK")
        sample_lesson.set_duration(60)
        lessons.append(sample_lesson)
    except Exception:
        pass

    while True:
        print("\n===== RIKKEI ACADEMY LMS SIMULATOR PRO =====")
        print("1. Khởi tạo bài học mới (Chọn loại bài học nội dung)")
        print("2. Xem thông tin bài học & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Cập nhật thời lượng & Nội dung bài học (Tính đa hình)")
        print("4. Xem chi tiết điểm thưởng hoàn thành bài học")
        print("5. Kiểm tra gộp thời lượng & So sánh độ dài bài học (Overloading)")
        print("6. Đồng bộ bài giảng lên Nền tảng Đám mây (Duck Typing)")
        print("7. Thoát chương trình")
        print("============================================")
        
        choice = input("Chọn chức năng (1-7): ").strip()

        if choice == "1":
            print("\n--- CHỌN LOẠI BÀI HỌC KHỞI TẠO ---")
            print("1. Video Lesson (Bài học Video Lý Thuyết)")
            print("2. Coding Challenge (Bài tập Thực Hành Code)")
            print("3. Hybrid Assessment (Bài Kiểm Tra Tổng Hợp)")
            
            type_choice = input("Chọn loại bài học (1-3): ").strip()
            if type_choice not in ["1", "2", "3"]:
                print("Lựa chọn không hợp lệ!")
                continue

            lesson_code = input("Nhập mã bài học 10 ký tự: ").strip()
            if not BaseLesson.validate_lesson_code(lesson_code):
                print("Mã bài học không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng LMS.")
                continue

            title = input("Nhập tiêu đề bài học: ")

            try:
                if type_choice == "1":
                    current_lesson = VideoLesson(lesson_code, title)
                    print("Khởi tạo bài học Video thành công!")
                elif type_choice == "2":
                    current_lesson = CodingChallenge(lesson_code, title)
                    print("Khởi tạo bài học Thực hành Code thành công!")
                elif type_choice == "3":
                    current_lesson = HybridAssessment(lesson_code, title)
                    print("Khởi tạo bài học Hybrid thành công!")
                
                current_lesson.set_duration(45)
                lessons.append(current_lesson)
                print(f"Tiêu đề bài học: {current_lesson.title}")

            except Exception as e:
                print(f"Khởi tạo thất bại: {e}")

        elif choice in ["2", "3", "4", "5", "6"]:
            if current_lesson is None:
                print("Lỗi: Bạn chưa khởi tạo bài học hiện tại. Vui lòng chọn chức năng 1 trước.")
                continue

            if choice == "2":
                print("\n--- THÔNG TIN BÀI HỌC HIỆN TẠI ---")
                print(f"Loại bài học: {type(current_lesson).__name__}")
                print(f"Nền tảng: {current_lesson.platform_name}")
                print(f"Mã bài học: {current_lesson.lesson_code}")
                print(f"Tiêu đề bài học: {current_lesson.title}")
                print(f"Thời lượng bài học: {current_lesson.duration_minutes} phút")
                
                if isinstance(current_lesson, VideoLesson):
                    print(f"Chất lượng video: {current_lesson.video_quality}")
                    print(f"Số lượt xem: {current_lesson.view_count} lượt")
                if isinstance(current_lesson, CodingChallenge):
                    print(f"Số lượng testcase lập trình: {current_lesson.number_of_testcases} bài")
                    print(f"Hệ số độ khó: {current_lesson.difficulty_multiplier}")
                
                print(f"Thứ tự kế thừa (MRO): {[cls.__name__ for cls in type(current_lesson).__mro__]}")

            elif choice == "3":
                print("\n--- CẬP NHẬT NỘI DUNG & THỜI LƯỢNG ---")
                print("1. Giả lập học viên tăng lượt xem video (Chỉ dành cho Video/Hybrid)")
                print("2. Cập nhật thông số bài học (Thời lượng, testcase...)")
                task_choice = input("Chọn tác vụ (1-2): ").strip()

                if task_choice == "1":
                    if isinstance(current_lesson, VideoLesson):
                        current_lesson.play_video()
                        print("Ghi nhận thành công! Học viên đã xem video bài học.")
                        print(f"Tổng số lượt xem hiện tại: {current_lesson.view_count} lượt.")
                    else:
                        print("Tác vụ này không khả dụng cho loại bài học hiện tại.")
                elif task_choice == "2":
                    try:
                        new_duration = float(input("Nhập thời lượng học tập mới (phút): ") or current_lesson.duration_minutes)
                        current_lesson.set_duration(new_duration)

                        new_data = {}
                        if isinstance(current_lesson, CodingChallenge):
                            tc_input = input("Nhập số lượng testcase kiểm thử mới bổ sung: ")
                            if tc_input:
                                new_data["number_of_testcases"] = int(tc_input)
                        
                        current_lesson.update_content(new_data)
                        print("Cập nhật thông số thành công!")
                        if isinstance(current_lesson, CodingChallenge):
                            print(f"Số lượng testcase hiện tại trên hệ thống: {current_lesson.number_of_testcases} testcases.")
                    except ValueError as e:
                        print(f"Lỗi: {e}")

            elif choice == "4":
                print("\n--- CHI TIẾT ĐIỂM THƯỞNG HOÀN THÀNH ---")
                print(f"Bài học: {current_lesson.title} (Loại: {type(current_lesson).__name__})")
                print(f"Điểm cơ sở hệ thống: {current_lesson.base_completion_points} XP")
                print(f"Thời lượng tích lũy: {current_lesson.duration_minutes} phút")
                if isinstance(current_lesson, CodingChallenge):
                    print(f"Số lượng testcase cấu hình: {current_lesson.number_of_testcases} bài")
                
                total_xp = current_lesson.calculate_completion_score()
                print(f"Tổng điểm kinh nghiệm (XP) nhận được khi hoàn thành: {total_xp} XP")

            elif choice == "5":
                print("\n--- ĐỒNG BỘ & SO SÁNH THỜI LƯỢNG (OPERATOR OVERLOADING) ---")
                print(f"Bài học hiện tại (A): {current_lesson.title} (Thời lượng: {current_lesson.duration_minutes} phút)")
                print("Danh sách bài học đối ứng khả dụng:")
                
                valid_others = [l for l in lessons if l != current_lesson]
                if not valid_others:
                    print("Không có bài học nào khác trong danh sách hệ thống để đối ứng.")
                    continue

                for idx, l in enumerate(valid_others):
                    print(f"{idx + 1}. {l.lesson_code} ({l.title} - Thời lượng: {l.duration_minutes} phút)")
                
                try:
                    target_idx = int(input("Chọn bài học đối ứng (B) từ danh sách: ")) - 1
                    if 0 <= target_idx < len(valid_others):
                        other_lesson = valid_others[target_idx]
                        
                        is_shorter = current_lesson < other_lesson
                        compare_str = "NGẮN HƠN" if is_shorter else "DÀI HƠN HOẶC BẰNG"
                        print(f"[Kết quả So sánh (__lt__)]: Thời lượng bài học A {compare_str} thời lượng bài học B.")
                        
                        total_time = current_lesson + other_lesson
                        print(f"[Kết quả Tổng hợp (__add__)]: Tổng thời lượng học tập của cả 2 bài học là: {total_time} phút.")
                    else:
                        print("Lựa chọn nằm ngoài danh mục.")
                except ValueError:
                    print("Dữ liệu nhập vào phải là số nguyên.")

            elif choice == "6":
                print("\n--- ĐỒNG BỘ BÀI GIẢNG LÊN NỀN TẢNG ĐÁM MÂY ---")
                print("1. Đồng bộ lên máy chủ AWS S3 Storage")
                print("2. Đồng bộ lên máy chủ Google Cloud Storage")
                cloud_choice = input("Chọn dịch vụ lưu trữ (1-2): ").strip()
                
                if cloud_choice == "1":
                    service = AWSS3StorageService()
                    sync_to_cloud(service, current_lesson)
                elif cloud_choice == "2":
                    service = GoogleCloudStorageService()
                    sync_to_cloud(service, current_lesson)
                else:
                    print("Lựa chọn dịch vụ không hợp lệ.")

        elif choice == "7":
            print("\nCảm ơn bạn đã trải nghiệm hệ thống Quản lý Bài học Rikkei Academy LMS Pro!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 7.")

if __name__ == "__main__":
    try:
        print("[Kiểm thử hệ thống] Đang thử nghiệm khởi tạo BaseLesson trực tiếp...")
        obj = BaseLesson("LMS1111111", "Test Abstract")
    except TypeError as e:
        print(f">> Bẫy thành công Lỗi kiểu dữ liệu hệ thống: {e} (Không cho phép khởi tạo trực tiếp BaseLesson)\n")
        
    main()