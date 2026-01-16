import 'package:flutter/material.dart';

class CustomField extends StatelessWidget {
  final String hintText;
  final TextEditingController controller;
  final bool isobscureText;
  const CustomField({
    super.key,
    required this.hintText,
    required this.controller,
    this.isobscureText = false,
  });

  @override
  Widget build(BuildContext context) {
    return TextFormField(
      controller: controller,
      decoration: InputDecoration(
        hintText: hintText,
        // border: OutlineInputBorder(),
      ),
      validator: (val) {
        if (val!.trim().isEmpty) {
          return 'Please enter $hintText';
        }
        return null;
      },
      obscureText: isobscureText,
      // obscuringCharacter: '0', (use this to customize the obscuring character)
    );
  }
}
