/**
 * @file config.h
 * @brief Global configuration constants for autonomous boat project.
 */

#ifndef CONFIG_H
#define CONFIG_H

#ifdef __cplusplus
extern "C" {
#endif

/* Navigation */

#define NAV_SAFE_DISTANCE_CM               (80.0f)
#define NAV_CRITICAL_DISTANCE_CM           (40.0f)
#define NAV_LOOP_DELAY_MS                  (50U)

/* HC-SR04 sensor */

#define SENSOR_TIMEOUT_US                  (30000U)
#define SENSOR_SAMPLE_COUNT                (3U)
#define SENSOR_TRIGGER_PULSE_US            (10U)

/* Motor */

#define MOTOR_CRUISE_SPEED_PERCENT         (65U)
#define MOTOR_SCAN_SPEED_PERCENT           (35U)
#define MOTOR_MIN_SPEED_PERCENT            (0U)
#define MOTOR_MAX_SPEED_PERCENT            (100U)

/* Servo */

#define SERVO_CENTER_ANGLE_DEG             (90.0f)
#define SERVO_LEFT_SCAN_ANGLE_DEG          (45.0f)
#define SERVO_RIGHT_SCAN_ANGLE_DEG         (135.0f)
#define SERVO_MIN_ANGLE_DEG                (0.0f)
#define SERVO_MAX_ANGLE_DEG                (180.0f)
#define SERVO_SETTLE_TIME_MS               (350U)

/* Typical servo pulse limits for 50 Hz PWM (example values). */
#define SERVO_MIN_PULSE_US                 (1000U)
#define SERVO_MAX_PULSE_US                 (2000U)
#define SERVO_PWM_PERIOD_US                (20000U)

/* Test helpers */

#define TEST_ENABLE_HELPERS                (1U)
#define TEST_MOTOR_RAMP_STEP_PERCENT       (10U)
#define TEST_MOTOR_RAMP_STEP_DELAY_MS      (300U)

#ifdef __cplusplus
}
#endif

#endif /* CONFIG_H */
