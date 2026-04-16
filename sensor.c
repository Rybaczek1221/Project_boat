/**
 * @file sensor.c
 * @brief HC-SR04 distance sensor implementation for STM32 HAL.
 */

#include "sensor.h"

#include "config.h"

static void Sensor_DelayUs(Sensor_Handle_t *sensor, uint32_t delay_us)
{
    __HAL_TIM_SET_COUNTER(sensor->htim_us, 0U);
    while (__HAL_TIM_GET_COUNTER(sensor->htim_us) < delay_us)
    {
    }
}

HAL_StatusTypeDef Sensor_Init(Sensor_Handle_t *sensor)
{
    if ((sensor == NULL) || (sensor->htim_us == NULL))
    {
        return HAL_ERROR;
    }

    /* Timer should be configured to 1 MHz for microsecond timing. */
    if (HAL_TIM_Base_Start(sensor->htim_us) != HAL_OK)
    {
        return HAL_ERROR;
    }

    return HAL_OK;
}

float Sensor_ReadDistanceCm(Sensor_Handle_t *sensor)
{
    uint32_t start_ms;
    uint32_t echo_us;

    if (sensor == NULL)
    {
        return -1.0f;
    }

    /* Trigger pulse for HC-SR04. */
    HAL_GPIO_WritePin(sensor->trig_port, sensor->trig_pin, GPIO_PIN_RESET);
    Sensor_DelayUs(sensor, 2U);
    HAL_GPIO_WritePin(sensor->trig_port, sensor->trig_pin, GPIO_PIN_SET);
    Sensor_DelayUs(sensor, SENSOR_TRIGGER_PULSE_US);
    HAL_GPIO_WritePin(sensor->trig_port, sensor->trig_pin, GPIO_PIN_RESET);

    /* Wait for ECHO rising edge with timeout protection. */
    start_ms = HAL_GetTick();
    while (HAL_GPIO_ReadPin(sensor->echo_port, sensor->echo_pin) == GPIO_PIN_RESET)
    {
        if ((HAL_GetTick() - start_ms) > 50U)
        {
            return -1.0f;
        }
    }

    /* Measure HIGH pulse width in microseconds. */
    __HAL_TIM_SET_COUNTER(sensor->htim_us, 0U);
    while (HAL_GPIO_ReadPin(sensor->echo_port, sensor->echo_pin) == GPIO_PIN_SET)
    {
        if (__HAL_TIM_GET_COUNTER(sensor->htim_us) > SENSOR_TIMEOUT_US)
        {
            return -1.0f;
        }
    }

    echo_us = __HAL_TIM_GET_COUNTER(sensor->htim_us);

    /* Sound speed conversion: distance = time * 0.0343 / 2. */
    return ((float)echo_us * 0.0343f) / 2.0f;
}

float Sensor_ReadDistanceFilteredCm(Sensor_Handle_t *sensor, uint8_t samples)
{
    uint8_t i;
    uint8_t valid_count = 0U;
    float value;
    float sum = 0.0f;

    if (samples == 0U)
    {
        return -1.0f;
    }

    for (i = 0U; i < samples; i++)
    {
        value = Sensor_ReadDistanceCm(sensor);
        if (value > 0.0f)
        {
            sum += value;
            valid_count++;
        }
        HAL_Delay(10U);
    }

    if (valid_count == 0U)
    {
        return -1.0f;
    }

    return sum / (float)valid_count;
}

uint8_t Sensor_IsObstacleDetected(Sensor_Handle_t *sensor, float threshold_cm)
{
    float distance_cm = Sensor_ReadDistanceFilteredCm(sensor, SENSOR_SAMPLE_COUNT);

    if (distance_cm < 0.0f)
    {
        return 0U;
    }

    return (distance_cm <= threshold_cm) ? 1U : 0U;
}

void Sensor_TestBurst(Sensor_Handle_t *sensor, uint8_t samples, float *out_avg_cm)
{
    if (out_avg_cm == NULL)
    {
        return;
    }

    *out_avg_cm = Sensor_ReadDistanceFilteredCm(sensor, samples);
}
