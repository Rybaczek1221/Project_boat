/**
 * @file servo.h
 * @brief Rudder servo control interface using PWM.
 */

#ifndef SERVO_H
#define SERVO_H

#ifdef __cplusplus
extern "C" {
#endif

#include "stm32l4xx_hal.h"
#include <stdint.h>

typedef struct
{
    TIM_HandleTypeDef *htim_pwm;
    uint32_t pwm_channel;

    uint16_t min_pulse_us;
    uint16_t max_pulse_us;
    uint16_t period_us;

    float current_angle_deg;
} Servo_Handle_t;

HAL_StatusTypeDef Servo_Init(Servo_Handle_t *servo);
void Servo_SetAngle(Servo_Handle_t *servo, float angle_deg);
void Servo_Center(Servo_Handle_t *servo);
float Servo_GetCurrentAngle(const Servo_Handle_t *servo);

void Servo_TestSweep(Servo_Handle_t *servo, float left_deg, float right_deg);

#ifdef __cplusplus
}
#endif

#endif /* SERVO_H */
