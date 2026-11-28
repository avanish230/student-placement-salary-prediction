
import 'dart:convert';
import 'package:http/http.dart' as http;

class ApiService {
  static const String baseUrl = 'http://127.0.0.1:8000';

  static Future<Map<String, dynamic>> predictPlacement(
      Map<String, dynamic> studentData) async {

    final url = Uri.parse('$baseUrl/predict-placement');

    print('API request started');
    print('Request URL: $url');

    final response = await http.post(
      url,
      headers: {
        'Content-Type': 'application/json',
      },
      body: jsonEncode(studentData),
    );

    print('Status Code: ${response.statusCode}');
    print('Response Body: ${response.body}');

    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      throw Exception('Prediction failed: ${response.body}');
    }
  }


  static Future<Map<String, dynamic>> predictSalary(
      Map<String, dynamic> studentData,
      ) async {

    final url = Uri.parse('$baseUrl/predict-salary');

    print('Salary API request started');

    final response = await http.post(
      url,
      headers: {
        'Content-Type': 'application/json',
      },
      body: jsonEncode(studentData),
    );

    print('Salary Status Code: ${response.statusCode}');
    print('Salary Response: ${response.body}');

    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      throw Exception(
        'Salary prediction failed: ${response.body}',
      );
    }
  }

}
