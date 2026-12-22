// API Helper для Flutter/React Native - Nutrition AI App
// Запросы к http://localhost:8000 или к вашему бэкенду в production

class ApiClient {
  // Базовый URL для тестирования (замените на ваш production URL)
  static const String baseUrl = 'http://localhost:8000';
  
  // Запросы к API
   
  // Получить всех пользователей
  static Future<List<Map<String, dynamic>>> getUsers() async {
    final response = await http.get(Uri.parse('$baseUrl/api/users'));
    if (response.statusCode == 200) {
      return json.decode(response.body) as List;
    } else {
      throw Exception('Failed to get users');
    }
  }
  
  // Получить пользователя по ID
  static Future<Map<String, dynamic>> getUser(String userId) async {
    final response = await http.get(Uri.parse('$baseUrl/api/users/$userId'));
    if (response.statusCode == 200) {
      return json.decode(response.body);
    } else {
      throw Exception('Failed to get user');
    }
  }
  
  // Создать пользователя
  static Future<Map<String, dynamic>> createUser(Map<String, dynamic> userData) async {
    final response = await http.post(
      Uri.parse('$baseUrl/api/users'),
      headers: {'Content-Type': 'application/json'},
      body: json.encode(userData),
    );
    if (response.statusCode == 201) {
      return json.decode(response.body);
    } else {
      throw Exception('Failed to create user');
    }
  }
  
  // Получить все продукты
  static Future<List<Map<String, dynamic>>> getProducts() async {
    final response = await http.get(Uri.parse('$baseUrl/api/products'));
    if (response.statusCode == 200) {
      return json.decode(response.body) as List;
    } else {
      throw Exception('Failed to get products');
    }
  }
  
  // Получить план питания пользователя
  static Future<List<Map<String, dynamic>>> getMealPlans(String userId) async {
    final response = await http.get(Uri.parse('$baseUrl/api/meal_plans/user/$userId'));
    if (response.statusCode == 200) {
      return json.decode(response.body) as List;
    } else {
      throw Exception('Failed to get meal plans');
    }
  }
}
