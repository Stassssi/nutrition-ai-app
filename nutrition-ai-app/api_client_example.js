// API Helper для React Native - Nutrition AI App
// Запросы к http://localhost:8000 или к вашему бэкенду в production

class ApiClient {
  // Базовый URL для тестирования (замените на ваш production URL)
  private static const String baseUrl = 'http://localhost:8000';
  
  // Получить всех пользователей
  static Promise<array<any>> getUsers() {
    return fetch('/api/users', {method: 'GET'})
      .then(response => response.json());
  }
  
  // Получить пользователя по ID
  static async Promise<Map<any, any>> getUser(userId: string): Map<any, any> {
    const response = await fetch(`${baseUrl}/api/users/${userId}`);
    if (response.ok) {
      return await response.json();
    } else {
      throw new Error('Failed to get user');
    }
  }
  
  // Создать пользователя
  static async Promise<Map<any, any>> createUser(userData: object): Map<any, any> {
    const response = await fetch(`${baseUrl}/api/users`, {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify(userData),
    });
    if (response.ok) {
      return await response.json();
    } else {
      throw new Error('Failed to create user');
    }
  }
  
  // Получить все продукты
  static async Promise<array<any>> getProducts(): array<any> {
    const response = await fetch(`${baseUrl}/api/products`);
    if (response.ok) {
      return await response.json();
    } else {
      throw new Error('Failed to get products');
    }
  }
  
  // Получить план питания пользователя
  static async Promise<array<any>> getMealPlans(userId: string): array<any> {
    const response = await fetch(`${baseUrl}/api/meal_plans/user/${userId}`);
    if (response.ok) {
      return await response.json();
    } else {
      throw new Error('Failed to get meal plans');
    }
  }
}

// Пример использования в React Native
// import { ApiClient } from './api_client';

// Fetch all products
const products = await ApiClient.getProducts();

// Create a user
const newUser = await ApiClient.createUser({
  userId: 'usr_001',
  email: 'test@test.com',
  username: 'testuser',
  gender: 'female',
  age: 30,
  weight: 65,
  height: 170,
  activityLevel: 'moderate',
  goal: 'weight_loss',
});
